"""Browser regression and independent decoding. Run from repository root."""
import base64
import json
import os
import sys
import tempfile
from pathlib import Path

import cairosvg
import cv2
import numpy as np
from playwright.sync_api import sync_playwright
from pyzbar.pyzbar import decode as zbar_decode

source = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / 'index.html'
html = source.read_text(encoding='utf-8')
expected = b'https://example.com'

def read_image(data):
    return cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_COLOR)


def read_zbar(image):
    return [symbol.data for symbol in zbar_decode(image)]


with sync_playwright() as pw:
    options = {'executable_path': os.environ['CHROMIUM_PATH']} if os.environ.get('CHROMIUM_PATH') else {}
    browser = pw.chromium.launch(**options)
    page = browser.new_page(viewport={'width': 1440, 'height': 960}, locale='en-US', accept_downloads=True)
    errors = []
    external_requests = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.on('request', lambda req: external_requests.append(req.url) if req.url.startswith(('http://', 'https://')) else None)
    # Opaque origin intentionally exercises storage-denied boot without a stub.
    page.set_content(html)
    page.set_default_timeout(10000)
    page.wait_for_function("document.querySelector('#statVer').innerText !== '—'")

    def preview():
        uri = page.locator('#qrCanvas').evaluate('(canvas) => canvas.toDataURL()')
        return read_image(base64.b64decode(uri.split(',')[1]))

    def verify_preview():
        image = preview()
        assert expected in read_zbar(image)
        assert cv2.QRCodeDetector().detectAndDecode(image)[0] == expected.decode()

    def download(button):
        with page.expect_download() as item:
            page.locator('#' + button).click()
        return Path(item.value.path()).read_bytes()

    verify_preview()
    print('PASS: opaque-origin storage-denied boot and default preview')
    page.locator('[data-tab=style]').click()
    for action in ('autoFixBtn', 'resetBtn'):
        page.locator('[data-preset=botanical]').click()
        page.locator('#' + action).click()
        verify_preview()
        print('PASS:', action, 'independent preview decode')

    for fmt in ('Png', 'Svg', 'Webp'):
        data = download('download' + fmt + 'Btn')
        if fmt == 'Svg':
            assert b'<svg' in data
            data = cairosvg.svg2png(bytestring=data, output_width=960)
        elif fmt == 'Png':
            assert data.startswith(b'\x89PNG\r\n\x1a\n')
        else:
            assert data[:4] == b'RIFF' and data[8:12] == b'WEBP'
        image = read_image(data)
        assert image is not None
        # ZBar independently decodes the original raster, OpenCV the 960px raster.
        assert expected in read_zbar(image), fmt
        resized = cv2.resize(image, (960, 960), interpolation=cv2.INTER_AREA)
        assert cv2.QRCodeDetector().detectAndDecode(resized)[0] == expected.decode(), fmt
        print('PASS: actual', fmt, 'export decoded')

    page.locator('[data-tab=content]').click()
    page.locator('#urlInput').fill('x' * 4000)
    assert page.locator('#errorBanner').is_visible()
    assert page.locator('#statVer').inner_text() == '—'
    assert page.locator('#qrCanvas').evaluate('(c) => c.getContext("2d").getImageData(0,0,c.width,c.height).data.every(v => v === 0)')
    page.locator('#urlInput').fill(expected.decode())
    verify_preview()
    print('PASS: overflow clears old QR and valid input recovers')
    page.evaluate('Object.defineProperty(navigator,"clipboard",{configurable:true,value:{writeText:()=>Promise.reject(Error("Denied"))}});document.execCommand=()=>false')
    page.locator('.payload-strip summary').click()
    page.locator('#copyPayloadBtn').click()
    page.wait_for_function("document.querySelector('#toast').textContent.includes('Copy failed')")
    print('PASS: clipboard denial does not claim success')

    page.locator('[data-tab=style]').click()
    page.locator('[data-bgmode=clean]').click()
    verify_preview()
    print('PASS: clean mode independent preview decode')
    for lang in ('en', 'zh-Hant', 'zh-Hans', 'ja'):
        page.locator('#langSelect').select_option(lang)
        assert page.locator('html').get_attribute('lang') == lang
    page.locator('#langSelect').select_option('en')
    page.locator('[data-tab=content]').click()
    for kind in ('url', 'wifi', 'vcard', 'whatsapp', 'email', 'phone', 'text', 'offlinePhoto', 'url'):
        page.locator('[data-type=' + kind + ']').click()
        assert not page.locator('#errorBanner').is_visible(), kind
    page.locator('[data-tab=style]').click()
    for attr, count in (('pattern', 14), ('eye', 7), ('preset', 8)):
        buttons = page.locator('[data-' + attr + ']')
        assert buttons.count() == count
        for button in buttons.all():
            button.click()
            assert not page.locator('#errorBanner').is_visible(), attr
    print('PASS: 4 locales, 8 content categories, 14 patterns, 7 eyes, 8 presets render')

    image = np.full((64, 96, 3), (190, 220, 210), dtype=np.uint8)
    data = cv2.imencode('.png', image)[1].tobytes()
    with tempfile.TemporaryDirectory() as tmpdir:
        photo_path = Path(tmpdir) / 'artqr-test-photo.png'
        photo_path.write_bytes(data)
        page.locator('[data-bgmode=photo]').click()
        with page.expect_file_chooser() as fc:
            page.locator('#dropzone').click()
        fc.value.set_files(str(photo_path))
        page.wait_for_function("document.querySelector('#fileNameLabel').textContent === 'artqr-test-photo.png'")
        assert page.locator('#fileInput').evaluate('el => el.value') == ''
        page.evaluate("document.querySelector('#fileNameLabel').textContent = 'pending'")
        with page.expect_file_chooser() as fc:
            page.locator('#dropzone').click()
        fc.value.set_files(str(photo_path))
        page.wait_for_function("document.querySelector('#fileNameLabel').textContent === 'artqr-test-photo.png'")
        assert page.locator('#fileInput').evaluate('el => el.value') == ''
        print('PASS: same photo re-pick reloads')

        page.locator('#removePhotoBtn').click()
        assert 'active' in page.locator('[data-bgmode=clean]').get_attribute('class')
        page.locator('[data-tab=content]').click()
        page.locator('[data-type=offlinePhoto]').click()
        assert page.locator('#errorBanner').is_visible()
        assert page.locator('#statVer').inner_text() == '—'
        assert page.locator('#decodedThumb').get_attribute('src') is None
        assert not page.locator('#decodedThumb').is_visible()
        assert page.locator('img[src^="http"]').count() == 0
        assert not external_requests, external_requests
        seen_msgs = set()
        for lang in ('en', 'zh-Hant', 'zh-Hans', 'ja'):
            page.locator('#langSelect').select_option(lang)
            msg = page.locator('#errorBanner').inner_text().strip()
            assert msg and msg not in seen_msgs, (lang, msg)
            seen_msgs.add(msg)
        page.locator('#langSelect').select_option('en')
        page.locator('[data-tab=style]').click()
        page.locator('[data-bgmode=photo]').click()
        with page.expect_file_chooser() as fc:
            page.locator('#dropzone').click()
        fc.value.set_files(str(photo_path))
        page.wait_for_function("document.querySelector('#fileNameLabel').textContent === 'artqr-test-photo.png'")
        page.locator('[data-tab=content]').click()
        assert not page.locator('#errorBanner').is_visible()
        assert page.locator('#decodedThumb').is_visible()
        assert page.locator('#decodedThumb').get_attribute('src').startswith('data:image/')
        assert page.locator('#payloadPreviewText').inner_text().startswith('data:image/')
        page.locator('[data-tab=style]').click()
        page.locator('#removePhotoBtn').click()
        assert page.locator('#decodedThumb').get_attribute('src') is None
        page.locator('[data-tab=content]').click()
        assert page.locator('#errorBanner').is_visible()
        page.locator('[data-type=url]').click()
        assert not external_requests, external_requests
        print('PASS: offlinePhoto missing-photo validation and zero external requests')

        page.locator('[data-tab=pro]').click()
        page.locator('#centerMode').select_option('logo')
        with page.expect_file_chooser() as fc:
            page.locator('#uploadLogoBtn').click()
        fc.value.set_files(str(photo_path))
        page.wait_for_function("document.querySelector('#logoFileName').textContent === 'artqr-test-photo.png'")
        assert page.locator('#logoFileInput').evaluate('el => el.value') == ''
        page.evaluate("document.querySelector('#logoFileName').textContent = 'pending'")
        with page.expect_file_chooser() as fc:
            page.locator('#uploadLogoBtn').click()
        fc.value.set_files(str(photo_path))
        page.wait_for_function("document.querySelector('#logoFileName').textContent === 'artqr-test-photo.png'")
        page.locator('#centerMode').select_option('none')
        print('PASS: logo re-pick works cleanly')

    page.locator('[data-tab=style]').click()
    page.locator('#resetBtn').click()
    assert page.locator('#syncEyeBtn').get_attribute('aria-pressed') == 'true'
    page.locator('#c1Hex').fill('1d4ed8')
    page.locator('#c1Hex').press('Enter')
    assert page.locator('#color1').input_value() == '#1d4ed8'
    assert page.locator('#eyeColor').input_value() == '#1d4ed8'
    page.locator('#c2Hex').fill('0d9488')
    page.locator('#c2Hex').press('Enter')
    assert page.locator('#colorMode').input_value() == 'linear'
    page.locator('#eyeHex').fill('#7a1b47')
    page.locator('#eyeHex').press('Enter')
    assert page.locator('#eyeColor').input_value() == '#7a1b47'
    assert page.locator('#syncEyeBtn').get_attribute('aria-pressed') == 'false'
    page.locator('#syncEyeBtn').click()
    assert page.locator('#eyeColor').input_value() == '#1d4ed8'
    page.locator('[data-pal=cobalt]').click()
    assert page.locator('#color1').input_value() == '#133a7c'
    assert page.locator('#color2').input_value() == '#2563eb'
    assert 'active' in page.locator('[data-pattern=classic]').get_attribute('class')
    page.locator('#fgSwatchTargets [data-colortarget=color1]').click()
    page.locator('#fgSwatchBar [data-sw="#991b1b"]').click()
    assert page.locator('#color1').input_value() == '#991b1b'
    page.locator('#c1Hex').fill('#fef08a')
    page.locator('#c1Hex').press('Enter')
    assert page.locator('#fixContrastBtn').is_visible()
    page.locator('#fixContrastBtn').click()
    assert not page.locator('#fixContrastBtn').is_visible()
    verify_preview()
    page.locator('[data-bgmode=clean]').click()
    page.locator('[data-canvas=gradient]').click()
    page.locator('#bgSwatchBar [data-bgsw="#edf2fa"]').click()
    assert page.locator('#cleanBg1').input_value() == '#edf2fa'
    page.locator('#swapBgBtn').click()
    assert page.locator('#cleanBg2').input_value() == '#edf2fa'
    page.locator('#resetBtn').click()
    print('PASS: color studio hex, eye sync, palettes, swatches, contrast fixer, clean bg')

    page.locator('[data-pattern=classic]').click()
    page.locator('[data-tab=pro]').click()
    page.locator('summary[data-i18n=proPortability]').click()
    cfg = json.loads(download('exportJsonBtn'))
    assert cfg['pattern'] == 'classic'
    page.locator('[data-tab=style]').click()
    page.locator('[data-pattern=liquid]').click()
    page.locator('#importJsonInput').set_input_files({'name': 'style.json', 'mimeType': 'application/json', 'buffer': json.dumps(cfg).encode()})
    page.wait_for_function("document.querySelector('[data-pattern=classic]').classList.contains('active')")
    print('PASS: supported style fields JSON round-trip')

    old_theme = page.locator('html').get_attribute('data-theme')
    page.locator('#themeBtn').click()
    assert page.locator('html').get_attribute('data-theme') != old_theme
    page.set_viewport_size({'width': 390, 'height': 844})
    assert page.evaluate('document.documentElement.scrollWidth === innerWidth')
    page.locator('#zoomToggleBtn').click()
    assert 'zoom-1to1' in (page.locator('#qrCanvas').get_attribute('class') or '')
    assert page.evaluate('document.documentElement.scrollWidth === innerWidth')
    for btn_id in ('zoomToggleBtn', 'downloadPngBtn', 'downloadSvgBtn', 'downloadWebpBtn', 'copyImgBtn'):
        box = page.locator('#' + btn_id).bounding_box()
        assert box is not None and box['x'] >= 0 and box['x'] + box['width'] <= 390, (btn_id, box)
    page.locator('#zoomToggleBtn').click()
    assert 'zoom-1to1' not in (page.locator('#qrCanvas').get_attribute('class') or '')
    png_data = download('downloadPngBtn')
    assert png_data.startswith(b'\x89PNG\r\n\x1a\n')
    assert not external_requests, external_requests
    assert not errors, errors
    print('PASS: theme, 390px mobile layout + 1:1 zoom toggle + export, zero external requests/errors')
    browser.close()
