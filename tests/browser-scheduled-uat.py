"""Scheduled browser UAT with a finite, real-operation journey rotation.

The suite never navigates to a decoded QR destination: all payloads use example.com.
Core runs one journey per five-minute slot; full runs the corresponding journey per
hour and the workflow also runs the broader browser regression suite.
"""
from __future__ import annotations

import base64
import datetime as dt
import os
from pathlib import Path

import cv2
import numpy as np
from playwright.sync_api import sync_playwright
from pyzbar.pyzbar import ZBarSymbol, decode as zbar_decode

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "index.html"
RESULTS = Path(os.environ.get("SCHEDULED_RESULTS_DIR", ROOT / "scheduled-results"))
SUITE = os.environ.get("SCHEDULED_SUITE", "core")
OVERRIDE = os.environ.get("SCHEDULED_JOURNEY")
JOURNEYS = ("content-export", "style-correction", "recovery-responsive")
NOW = dt.datetime.now(dt.timezone.utc)
if OVERRIDE:
    assert OVERRIDE in JOURNEYS, f"unknown SCHEDULED_JOURNEY={OVERRIDE}"
    JOURNEY_INDEX = JOURNEYS.index(OVERRIDE)
elif SUITE == "full":
    JOURNEY_INDEX = NOW.hour % len(JOURNEYS)
else:
    JOURNEY_INDEX = (NOW.minute // 5) % len(JOURNEYS)
JOURNEY = JOURNEYS[JOURNEY_INDEX]
PAYLOAD = f"https://example.com/artqr-scheduled-uat/{JOURNEY}"


def image_from_png(data: bytes):
    image = cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_COLOR)
    assert image is not None, "PNG could not be decoded by OpenCV"
    return image


def zbar_payloads(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return [symbol.data.decode("utf-8") for symbol in zbar_decode(gray, symbols=[ZBarSymbol.QRCODE])]


def assert_decodes(image, label: str):
    assert PAYLOAD in zbar_payloads(image), f"ZBar did not decode {label}"
    decoded, _, _ = cv2.QRCodeDetector().detectAndDecode(image)
    assert decoded == PAYLOAD, f"OpenCV decoded {label} as {decoded!r}"


def preview_image(page):
    data_url = page.locator("#qrCanvas").evaluate("canvas => canvas.toDataURL('image/png')")
    return image_from_png(base64.b64decode(data_url.split(",", 1)[1]))


def download_png(page, resolution="1024"):
    page.locator("#pngRes").select_option(resolution)
    with page.expect_download() as download_info:
        page.locator("#downloadPngBtn").click()
    download = download_info.value
    expected_name = f"artqr-url-{resolution}px.png"
    assert download.suggested_filename == expected_name
    path = RESULTS / f"{JOURNEY}-{resolution}-{download.suggested_filename}"
    download.save_as(path)
    return path.read_bytes()


def set_payload(page):
    page.locator("[data-tab=content]").click()
    page.locator("#urlInput").fill(PAYLOAD)
    page.wait_for_function("document.querySelector('#statVer').innerText !== '—'")
    assert page.locator("#errorBanner").is_hidden()


def run_journey(page):
    set_payload(page)
    if JOURNEY == "content-export":
        # Real content and export flow: URL input, PNG at two sizes, and SVG.
        assert_decodes(preview_image(page), "content preview")
        assert_decodes(image_from_png(download_png(page, "1024")), "content 1024 PNG")
        assert_decodes(image_from_png(download_png(page, "2048")), "content 2048 PNG")
        page.locator("#pngRes").select_option("1024")
        version = page.locator("#statVer").inner_text().split()[0]
        with page.expect_download() as item:
            page.locator("#downloadSvgBtn").click()
        assert item.value.suggested_filename == f"artqr-url-{version}.svg"
        svg_path = RESULTS / f"{JOURNEY}-{version}.svg"
        item.value.save_as(svg_path)
        assert b"<svg" in svg_path.read_bytes()
    elif JOURNEY == "style-correction":
        # Exercise style controls and all four error-correction levels, not metadata.
        page.locator("[data-tab=style]").click()
        page.locator("[data-preset=cyanotype]").click()
        page.locator("[data-pattern=classic]").click()
        page.locator("[data-eye=dots]").click()
        page.locator("[data-bgmode=clean]").click()
        page.locator("[data-canvas=gradient]").click()
        for level in ("H", "Q", "M", "L"):
            page.locator("[data-tab=pro]").click()
            page.locator("#ecSelect").select_option(level, force=True)
            page.locator("[data-tab=style]").click()
            assert_decodes(preview_image(page), f"style {level} preview")
        assert_decodes(image_from_png(download_png(page, "1024")), "styled PNG")
    else:
        # Exercise invalid-input clearing, recovery, language state, and compact UI.
        page.locator("#urlInput").fill("x" * 4000)
        assert page.locator("#errorBanner").is_visible()
        assert page.locator("#statVer").inner_text() == "—"
        page.locator("#urlInput").fill(PAYLOAD)
        page.wait_for_function("document.querySelector('#statVer').innerText !== '—'")
        for lang in ("en", "zh-Hant", "ja"):
            page.locator("#langSelect").select_option(lang)
            assert page.locator("html").get_attribute("lang") == lang
        page.locator("#langSelect").select_option("en")
        assert_decodes(preview_image(page), "recovered preview")
        assert page.evaluate("document.documentElement.scrollWidth === document.documentElement.clientWidth")


def run_viewport(browser, name: str, width: int, height: int, touch: bool = False):
    context = browser.new_context(
        viewport={"width": width, "height": height}, has_touch=touch, is_mobile=touch,
        locale="en-US", accept_downloads=True,
    )
    page = context.new_page()
    page.set_default_timeout(10000)
    try:
        page.goto(SOURCE.as_uri(), wait_until="domcontentloaded")
        run_journey(page)
        print(f"PASS: {JOURNEY} journey at {name} {width}x{height}")
    except Exception:
        RESULTS.mkdir(parents=True, exist_ok=True)
        page.screenshot(path=RESULTS / f"failure-{JOURNEY}-{name}-{width}x{height}.png", full_page=True)
        raise
    finally:
        context.close()


def main():
    RESULTS.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as playwright:
        options = {"executable_path": os.environ["CHROMIUM_PATH"]} if os.environ.get("CHROMIUM_PATH") else {}
        browser = playwright.chromium.launch(**options)
        try:
            for name, width, height, touch in (
                ("desktop", 1440, 960, False),
                ("touch", 390, 844, True),
                ("compact", 320, 720, False),
            ):
                run_viewport(browser, name, width, height, touch)
        finally:
            browser.close()
    print(f"PASS: suite={SUITE} journey={JOURNEY} cycle={len(JOURNEYS)} payload={PAYLOAD}")


if __name__ == "__main__":
    main()
