"""Browser regression and independent decoding. Run from repository root."""
import argparse
import base64
import hashlib
import json
import os
import subprocess
import tempfile
from pathlib import Path

import cv2
import numpy as np
import resvg_py
from playwright.sync_api import expect, sync_playwright
from pyzbar.pyzbar import ZBarSymbol, decode as zbar_decode

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('source', nargs='?', type=Path, default=Path(__file__).resolve().parents[1] / 'index.html')
parser.add_argument('--run-meta', type=Path, help='Write browser and tested HTML provenance to this JSON file')
args = parser.parse_args()
source = args.source.resolve()
source_bytes = source.read_bytes()
html = source_bytes.decode('utf-8')
html_sha256 = hashlib.sha256(source_bytes).hexdigest()
expected = b'https://example.com'


def tested_commit():
    git = ['git', '-C', str(source.parent)]
    try:
        commit = subprocess.check_output([*git, 'rev-parse', 'HEAD'], stderr=subprocess.DEVNULL).decode().strip()
        committed_html = subprocess.check_output([*git, 'show', f'{commit}:./{source.name}'], stderr=subprocess.DEVNULL)
    except (OSError, subprocess.CalledProcessError):
        return None
    return commit if committed_html == source_bytes else None


def read_image(data):
    return cv2.imdecode(np.frombuffer(data, np.uint8), cv2.IMREAD_COLOR)


def rasterize_svg(data):
    png = resvg_py.svg_to_bytes(svg_string=data.decode('utf-8'), width=960, background='white')
    return read_image(png)


def read_zbar(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return [symbol.data for symbol in zbar_decode(gray, symbols=[ZBarSymbol.QRCODE])]


def download(page, action, filename):
    with page.expect_download() as item:
        action()
    assert item.value.suggested_filename == filename
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / filename
        item.value.save_as(path)
        return path.read_bytes()


def verify_exported_qr(image):
    assert expected in read_zbar(image)
    resized = cv2.resize(image, (960, 960), interpolation=cv2.INTER_AREA)
    assert cv2.QRCodeDetector().detectAndDecode(resized)[0] == expected.decode()


def verify_offline_editor(browser):
    with tempfile.TemporaryDirectory(prefix='artqr-offline-') as tmpdir:
        standalone = Path(tmpdir) / 'index.html'
        standalone.write_bytes(source_bytes)
        context = browser.new_context(
            offline=True, locale='en-US', viewport={'width': 1440, 'height': 960}, accept_downloads=True
        )
        try:
            page = context.new_page()
            page.set_default_timeout(10000)
            requests = []
            errors = []
            page.on('request', lambda req: requests.append(req.url) if req.url.startswith(('http://', 'https://')) else None)
            page.on('pageerror', lambda error: errors.append(str(error)))
            page.goto(standalone.as_uri())
            page.locator('[data-tab=style]').click()
            image = np.full((64, 96, 3), (190, 220, 210), dtype=np.uint8)
            photo = cv2.imencode('.png', image)[1].tobytes()
            page.locator('#fileInput').set_input_files({
                'name': 'artqr-offline.png', 'mimeType': 'image/png', 'buffer': photo,
            })
            expect(page.locator('#fileNameLabel')).to_have_text('artqr-offline.png')
            page.locator('#previewFixBtn').click()
            page.locator('#pngRes').select_option('1024')
            png = download(page, page.locator('#downloadPngBtn').click, 'artqr-url-1024px.png')
            verify_exported_qr(read_image(png))
            version = page.locator('#statVer').inner_text().split()[0]
            svg = download(page, page.locator('#downloadSvgBtn').click, f'artqr-url-{version}.svg')
            assert b'data:image/jpeg;base64,' in svg
            verify_exported_qr(rasterize_svg(svg))
            assert not requests, requests
            assert not errors, errors
        finally:
            context.close()
    print('PASS: standalone HTML opened offline, imported a photo and exported decodable PNG and SVG with zero HTTP(S) requests')


def verify_image_exports(page):
    for res in (1024, 2048, 4096):
        page.locator('#pngRes').select_option(str(res))
        data = download(page, page.locator('#downloadPngBtn').click, f'artqr-url-{res}px.png')
        assert data.startswith(b'\x89PNG\r\n\x1a\n')
        image = read_image(data)
        assert image is not None and image.shape[1] == res, res
        verify_exported_qr(image)

    page.locator('#pngRes').select_option('1024')
    data = download(page, lambda: page.keyboard.press('Control+Shift+E'), 'artqr-url-1024px.png')
    assert data.startswith(b'\x89PNG\r\n\x1a\n')
    assert expected in read_zbar(read_image(data))

    version = page.locator('#statVer').inner_text().split()[0]
    data = download(page, page.locator('#downloadSvgBtn').click, f'artqr-url-{version}.svg')
    assert b'<svg' in data
    verify_exported_qr(rasterize_svg(data))

    page.locator('#pngRes').select_option('2048')
    can_encode_webp = page.evaluate("""() => new Promise(resolve => {
        const canvas = document.createElement('canvas');
        canvas.width = canvas.height = 1;
        canvas.toBlob(blob => resolve(blob?.type === 'image/webp'), 'image/webp');
    })""")
    if not can_encode_webp:
        unexpected_downloads = []

        def record_download(item):
            unexpected_downloads.append(item)

        page.on('download', record_download)
        page.locator('#downloadWebpBtn').click()
        expect(page.locator('#toast.show')).to_have_text('WebP export is unavailable in this browser. Download PNG or SVG.')
        page.remove_listener('download', record_download)
        assert not unexpected_downloads
        print('PASS: browser without a WebP encoder directs users to PNG or SVG')
        return

    data = download(page, page.locator('#downloadWebpBtn').click, 'artqr-url-2048px.webp')
    assert data[:4] == b'RIFF' and data[8:12] == b'WEBP'
    webp_image = read_image(data)
    assert webp_image is not None and webp_image.shape[1] == 2048
    verify_exported_qr(webp_image)
    print('PASS: WebP download decoded')


def verify_color_controls(page):
    page.locator('[data-tab=style]').click()
    for picker, hex_id, color in (('color1', 'c1Hex', '#1d4ed8'),
                                  ('color2', 'c2Hex', '#0d9488'),
                                  ('eyeColor', 'eyeHex', '#7a1b47')):
        page.locator('#' + picker).fill(color)
        assert page.locator('#' + hex_id).input_value() == color

    for mode in ('solid', 'linear', 'radial', 'aurora', 'photoTint'):
        page.locator(f'#colorModePills .cm-pill[data-cm="{mode}"]').click()
        assert page.locator('#colorMode').input_value() == mode
        assert page.locator('#colorModePills .cm-pill.active').get_attribute('data-cm') == mode

    page.locator('#c1Hex').fill('123abc')
    page.locator('#c1Hex').press('Enter')
    assert page.locator('#color1').input_value() == '#123abc'
    assert page.locator('#colorPaletteRow .pal-chip:visible').count() == 8
    assert page.locator('#fgSwatchBar .sw-dot:visible').count() == 12
    page.locator('[data-bgmode=clean]').click()
    page.locator('[data-canvas=gradient]').click()
    assert page.locator('#bgSwatchBar .sw-dot:visible').count() == 8
    page.locator('#resetBtn').click()


def verify_finder_styles(page):
    presets = page.locator('[data-preset]').evaluate_all('(buttons) => buttons.map(b => b.dataset.preset)')
    patterns = page.locator('[data-pattern]').evaluate_all('(buttons) => buttons.map(b => b.dataset.pattern)')
    failures = []
    for preset in presets:
        page.locator(f'[data-preset={preset}]').evaluate('(button) => button.click()')
        for pattern in patterns:
            samples = page.evaluate("""pattern => {
                document.querySelector(`[data-pattern=${pattern}]`).click();
                return Array.from(document.querySelectorAll('[data-eye]'), button => {
                    button.click();
                    return [button.dataset.eye, document.querySelector('#qrCanvas').toDataURL().split(',')[1]];
                });
            }""", pattern)
            for eye, png in samples:
                image = read_image(base64.b64decode(png))
                if expected not in read_zbar(image):
                    failures.append((preset, pattern, eye))
    assert not failures, failures
    print(f'PASS: ZBar decoded all {len(presets) * len(patterns) * len(samples)} preset/pattern/finder combinations')


def verify_language_selector(page):
    for width in (320, 390, 430, 900):
        page.set_viewport_size({'width': width, 'height': 844})
        for lang in ('en', 'zh-Hant', 'zh-Hans', 'ja'):
            page.locator('#langSelect').select_option(lang)
            assert page.locator('html').get_attribute('lang') == lang
            fits = page.locator('#langSelect').evaluate("""select => {
                const nativeSelect = select.cloneNode(true);
                nativeSelect.removeAttribute('id');
                nativeSelect.value = select.value;
                Object.assign(nativeSelect.style, {position: 'fixed', visibility: 'hidden', width: 'auto', minWidth: '0'});
                select.after(nativeSelect);
                const fits = select.getBoundingClientRect().width >= nativeSelect.getBoundingClientRect().width;
                nativeSelect.remove();
                return fits;
            }""")
            assert fits, (width, lang)
            assert page.evaluate('document.documentElement.scrollWidth === document.documentElement.clientWidth'), width
            reset = page.locator('#resetBtn').bounding_box()
            assert reset and reset['x'] + reset['width'] <= width, (width, lang, reset)
    page.set_viewport_size({'width': 390, 'height': 844})
    page.locator('#langSelect').select_option('en')
    print('PASS: native language labels fit and Reset stays visible at 320/390/430/900px')


with sync_playwright() as pw:
    options = {'executable_path': os.environ['CHROMIUM_PATH']} if os.environ.get('CHROMIUM_PATH') else {}
    browser = getattr(pw, os.environ.get('PLAYWRIGHT_BROWSER', 'chromium')).launch(**options)
    metadata = {
        'commit': tested_commit(),
        'html_bytes': len(source_bytes),
        'html_sha256': html_sha256,
        'browser': browser.browser_type.name,
        'browser_version': browser.version,
    }
    if args.run_meta:
        args.run_meta.parent.mkdir(parents=True, exist_ok=True)
        args.run_meta.write_text(json.dumps(metadata, indent=2) + '\n', encoding='utf-8')
    print(f'Testing {source.name} (SHA-256 {html_sha256})')
    print(f'Git revision {metadata["commit"] or "unavailable for these HTML bytes"}')
    print(f'Browser {metadata["browser"]} {metadata["browser_version"]}')
    verify_offline_editor(browser)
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

    verify_preview()
    print('PASS: opaque-origin storage-denied boot and default preview')
    verify_finder_styles(page)

    page.locator('[data-tab=style]').click()
    for action in ('autoFixBtn', 'previewFixBtn', 'resetBtn'):
        page.locator('[data-preset=botanical]').click()
        page.locator('#' + action).click()
        verify_preview()
        print('PASS:', action, 'independent preview decode')

    verify_image_exports(page)
    print('PASS: desktop PNG (1024/2048/4096), keyboard shortcut and SVG downloads decoded')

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
    page.locator('[data-canvas=transparent]').click()
    page.locator('#pngRes').select_option('2048')
    for eye in ('square', 'dots', 'heart'):
        page.locator(f'[data-eye={eye}]').click()
        version = page.locator('#statVer').inner_text().split()[0]
        trans_svg = download(page, page.locator('#downloadSvgBtn').click, f'artqr-url-{version}.svg')
        assert b'fill-rule="evenodd"' in trans_svg
        verify_exported_qr(rasterize_svg(trans_svg))
        if eye != 'square':
            png = download(page, page.locator('#downloadPngBtn').click, 'artqr-url-2048px.png')
            opaque = cv2.imdecode(np.frombuffer(png, np.uint8), cv2.IMREAD_UNCHANGED)
            color, alpha = opaque[:, :, :3], opaque[:, :, 3:] / 255
            verify_exported_qr(np.round(color * alpha + 255 * (1 - alpha)).astype(np.uint8))
    page.locator('[data-canvas=white]').click()
    page.locator('#resetBtn').click()
    print('PASS: clean mode and transparent SVG export decode cleanly')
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

    verify_color_controls(page)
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
    cfg = json.loads(download(page, page.locator('#exportJsonBtn').click, 'artqr-style.json'))
    assert cfg['pattern'] == 'classic'
    page.locator('[data-tab=style]').click()
    page.locator('[data-pattern=liquid]').click()
    page.locator('#importJsonInput').set_input_files({'name': 'style.json', 'mimeType': 'application/json', 'buffer': json.dumps(cfg).encode()})
    page.wait_for_function("document.querySelector('[data-pattern=classic]').classList.contains('active')")
    print('PASS: supported style fields JSON round-trip')

    old_theme = page.locator('html').get_attribute('data-theme')
    page.locator('#themeBtn').click()
    assert page.locator('html').get_attribute('data-theme') != old_theme
    assert not external_requests, external_requests
    assert not errors, errors
    page.close()

    page = browser.new_page(viewport={'width': 390, 'height': 844}, has_touch=True, locale='en-US', accept_downloads=True)
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.on('request', lambda req: external_requests.append(req.url) if req.url.startswith(('http://', 'https://')) else None)
    page.set_content(html)
    page.wait_for_function("document.querySelector('#statVer').innerText !== '—'")
    verify_language_selector(page)
    verify_color_controls(page)
    print('PASS: 390px touch Color Studio pickers, color modes, palettes and swatches')
    page.locator('#themeBtn').click()
    assert page.evaluate('document.documentElement.scrollWidth === document.documentElement.clientWidth')
    page.locator('#zoomToggleBtn').click()
    assert 'zoom-1to1' in (page.locator('#qrCanvas').get_attribute('class') or '')
    assert page.evaluate('document.documentElement.scrollWidth === document.documentElement.clientWidth')
    for btn_id in ('zoomToggleBtn', 'downloadPngBtn', 'downloadSvgBtn', 'downloadWebpBtn', 'copyImgBtn'):
        box = page.locator('#' + btn_id).bounding_box()
        assert box is not None and box['x'] >= 0 and box['x'] + box['width'] <= 390, (btn_id, box)
    page.locator('#zoomToggleBtn').click()
    assert 'zoom-1to1' not in (page.locator('#qrCanvas').get_attribute('class') or '')
    verify_image_exports(page)
    page.locator('[data-tab=pro]').click()
    page.locator('summary[data-i18n=proPortability]').click()
    cfg = json.loads(download(page, page.locator('#exportJsonBtn').click, 'artqr-style.json'))
    assert cfg['pattern'] == 'classic' and cfg['colorMode'] == 'solid'
    assert not external_requests, external_requests
    assert not errors, errors
    print('PASS: theme, 390px mobile layout + 1:1 zoom toggle + export, zero external requests/errors')
    browser.close()
