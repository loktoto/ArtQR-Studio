# Development and deployment

## Local use
No npm dependencies or build step. Download the repository and open index.html, or serve it locally:

```sh
python3 -m http.server 8080
```
Open http://localhost:8080. The browser handles encoding, photo processing and exports.

## Structure
- index.html: UI, CSS, QR encoder, renderer and localization.
- docs/: multilingual guide, test notes, support details.
- tests/qr-encoder.test.cjs: dependency-free encoder smoke test.
- vercel.json: static hosting security headers.

## Hosting
Vercel production: https://artqr-studio.vercel.app/
Cloudflare Pages mirror: https://artqr-studio.pages.dev/

Both are deployed directly from the repository snapshot (`index.html`, with `vercel.json` for Vercel and `_headers` for Cloudflare Pages) via provider APIs rather than automatic Git integrations. To update, redeploy the reviewed `index.html` (and `_headers` / `vercel.json` security headers) on both providers. For a future Git-linked setup, connect this repository in the provider dashboard and set framework to Other, build command empty, and output directory to the root folder containing `index.html`.

Do not upload credentials or enable paid services without reviewing costs. No custom domain, environment variables or backend are needed. Cloudflare Pages serves static `index.html` and `_headers` directly without using a `workers.dev` account subdomain or Worker request quotas.

## Testing
Run node --test tests/qr-encoder.test.cjs. Test final graphics with real scanners and check the four languages and mobile/desktop browsers before releases.

## Browser regression tests

Use Python 3.12 or 3.13. On Debian/Ubuntu, install the native decoder/rasterizer libraries, create an isolated environment and install Chromium:

```sh
sudo apt-get update && sudo apt-get install -y libzbar0 libcairo2
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r tests/requirements.txt
python -m playwright install --with-deps chromium
python tests/browser-regression.py
```

For a preinstalled Chromium, set CHROMIUM_PATH to its executable. The suite uses an isolated document to exercise restricted storage; it does not represent anonymous hosted access, device cameras or Safari/Firefox. ZBar and OpenCV are independent of the application QR encoder. Only the test environment needs these dependencies; the product remains a single HTML file.
