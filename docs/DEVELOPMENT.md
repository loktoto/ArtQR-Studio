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
- tests/: dependency-free encoder tests and Playwright browser regression.
- vercel.json and _headers: static hosting security headers.

## Hosting
Vercel production: https://artqr-studio.vercel.app/
Cloudflare Pages mirror: https://artqr-studio.pages.dev/

Both are deployed directly from the repository snapshot (`index.html`, with `vercel.json` for Vercel and `_headers` for Cloudflare Pages) via provider APIs rather than automatic Git integrations. To update, redeploy the reviewed `index.html` (and `_headers` / `vercel.json` security headers) on both providers. For a future Git-linked setup, connect this repository in the provider dashboard and set framework to Other, build command empty, and output directory to the root folder containing `index.html`.

See the [release guide](RELEASING.md) for packaging, post-deployment checks and rollback.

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
python tests/browser-regression.py --run-meta test-results/run-meta.json
```

For a preinstalled Chromium, set `CHROMIUM_PATH` to its executable. To run the suite in Firefox, install it with `python -m playwright install firefox` and run `PLAYWRIGHT_BROWSER=firefox python tests/browser-regression.py`.

The suite records the browser, SHA-256 of the HTML it tested, and Git revision when the HTML matches the checkout's `HEAD`. For edited HTML and files copied out of Git, the hash still identifies the bytes and the revision is `null`. CI uploads this record as `browser-regression-metadata`.

The suite exercises restricted storage and checks real PNG, SVG and JSON downloads at desktop and touch viewport sizes. It also checks WebP downloads on browsers with a WebP canvas encoder and verifies that other browsers direct users to PNG or SVG. ZBar and OpenCV independently decode the QR images. Hosted access and physical device scanning require separate checks. Only the test environment needs these dependencies.

For an existing scheduled runner, invoke this same command from the checkout to keep the assertions and recorded revision in sync with the repository. The suite accepts a path to a specific HTML file as its first argument.
