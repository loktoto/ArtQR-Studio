"""Small scheduled browser UAT for the single-file editor."""
from __future__ import annotations

import base64
import os
from pathlib import Path

import cv2
import numpy as np
from playwright.sync_api import sync_playwright
from pyzbar.pyzbar import ZBarSymbol, decode as zbar_decode

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "index.html"
RESULTS = Path(os.environ.get("SCHEDULED_RESULTS_DIR", ROOT / "scheduled-results"))
RUN_ID = os.environ.get("GITHUB_RUN_ID", "local")
ATTEMPT = os.environ.get("GITHUB_RUN_ATTEMPT", "1")
PAYLOAD = f"https://example.com/artqr-scheduled-uat/{RUN_ID}/{ATTEMPT}"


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


def download_png(page):
    page.locator("#pngRes").select_option("1024")
    with page.expect_download() as download_info:
        page.locator("#downloadPngBtn").click()
    download = download_info.value
    assert download.suggested_filename == "artqr-url-1024px.png"
    path = RESULTS / download.suggested_filename
    download.save_as(path)
    return path.read_bytes()


def run_viewport(browser, name: str, width: int, height: int, touch: bool = False):
    context = browser.new_context(
        viewport={"width": width, "height": height},
        has_touch=touch,
        is_mobile=touch,
        locale="en-US",
        accept_downloads=True,
    )
    page = context.new_page()
    page.set_default_timeout(10000)
    try:
        page.goto(SOURCE.as_uri(), wait_until="domcontentloaded")
        page.locator("[data-tab=content]").click()
        page.locator("#urlInput").fill(PAYLOAD)
        page.wait_for_function("document.querySelector('#statVer').innerText !== '—'")
        assert page.locator("#errorBanner").is_hidden()
        assert_decodes(preview_image(page), f"{name} preview")
        assert_decodes(image_from_png(download_png(page)), f"{name} PNG")
        print(f"PASS: {name} {width}x{height} preview and PNG decode")
    except Exception:
        RESULTS.mkdir(parents=True, exist_ok=True)
        page.screenshot(path=RESULTS / f"failure-{name}-{width}x{height}.png", full_page=True)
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
    print(f"PASS: scheduled core UAT payload {PAYLOAD}")


if __name__ == "__main__":
    main()
