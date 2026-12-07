# Development and deployment

[Documentation](README.md) · [User guide](GUIDE.md) · [Testing](TESTING.md) · [Releasing](RELEASING.md)

## Local use

Open [index.html](../index.html) in a browser or serve the checkout over localhost to try features such as clipboard access.

```sh
python -m http.server 8080
```

Open `http://localhost:8080`. The app has no install step, runtime dependencies or backend.

## Architecture

The production artifact is one HTML file. Development tools are separate from the runtime.

```mermaid
flowchart LR
    A[Content and photo] --> B[Browser-local editor state]
    B --> C[UTF-8 QR encoder]
    C --> D[QR matrix]
    B --> E[Style and photo controls]
    D --> F[Canvas and SVG renderers]
    E --> F
    F --> G[Preview and scan diagnostics]
    F --> H[PNG / SVG / WebP]
    B --> I[Style JSON]
```

No application upload endpoint, database or runtime dependency is required. The two static hosts supply the same application format; release verification checks their exact content and headers. The editor's local-only design does not prevent a hosting provider from recording access logs.

## Structure

```text
index.html                 Standalone editor and application code
_headers                   Cloudflare Pages response headers
vercel.json                Vercel response headers
docs/                      User guide and engineering docs
  images/examples/         Original artwork and verified QR exports
  images/screenshots/      Desktop and mobile UI captures
  support/                 Optional support
tests/                     QR encoder and browser regression suites
.github/                   Test workflows and issue and PR templates
```

Search for these landmarks in [index.html](../index.html).

| Area | Code landmark |
| --- | --- |
| Styles and editor markup | `<style>` and `<main class="workspace">` |
| Interface languages and state | `I18N`, `state` and `applyI18n()` |
| Content and QR encoding | `buildPayload()` and `QR.encode()` |
| Preview, raster exports and vector exports | `renderQRToCanvas()` and `buildScalableSVG()` |
| Finder geometry shared by the renderers | `FINDER_RADII` and `finderAccentPaths()` |
| Scan feedback, reset and color controls | `updateDiagnostics()`, `applyScanSafeStyle()` and `syncColorUI()` |

## Testing

```sh
node --test tests/qr-encoder.test.cjs
```

The encoder and documentation-link suites are dependency-free. The same command also checks local Markdown links and image paths, preventing broken repository navigation after file moves. Run the browser suite when changing the editor, rendering, exports or language layout.

### Browser regression tests

Use Python 3.12 or 3.13. On Debian or Ubuntu, install ZBar and the test packages in an isolated environment.

```sh
sudo apt-get update && sudo apt-get install -y libzbar0
python -m venv .venv
. .venv/bin/activate
python -m pip install -r tests/requirements.txt
python -m playwright install --with-deps chromium
python tests/browser-regression.py --run-meta test-results/run-meta.json
```

On Windows, use the equivalent virtual environment commands from PowerShell.

```powershell
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r tests/requirements.txt
.venv/Scripts/python.exe -m playwright install chromium
.venv/Scripts/python.exe tests/browser-regression.py --run-meta test-results/run-meta.json
```

Set `CHROMIUM_PATH` to use an existing Chromium executable. Install Firefox or WebKit with Playwright and set `PLAYWRIGHT_BROWSER` to `firefox` or `webkit` to run the same suite there. In a scheduled runner, invoke this suite directly from a current checkout so its assertions and recorded revision stay in sync.

The suite accepts an HTML path as its first argument. With `--run-meta`, it writes the browser version and SHA-256 of the tested file. It includes the Git commit when the HTML matches the checkout's `HEAD`. GitHub Actions saves this as `browser-regression-metadata`. See [coverage and release checks](TESTING.md).

## Hosting

[Vercel](https://artqr-studio.vercel.app/) and the [Cloudflare Pages mirror](https://artqr-studio.pages.dev/) use separate static snapshot deployments. The release files are `index.html` and the appropriate host header configuration. No database, environment variables or build command are required. Follow the [release guide](RELEASING.md) to deploy one verified revision to both hosts and confirm their responses match.
