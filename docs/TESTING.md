# Testing and limitations

## 2026-12-07 — transparent SVG fix and pre-release verification

All 16 encoder tests passed (`node --test tests/qr-encoder.test.cjs`). The [browser regression suite](../tests/browser-regression.py) passed in Windows Chromium `158.0.8127.18` (with `resvg_py` rasterizing SVG exports in place of `cairosvg`, as `libcairo-2.dll` is not installed on the test host), covering all 17 assertion groups including transparent SVG export decoding (`fill-rule="evenodd"`). Extended local HTTP server checks with the `vercel.json` CSP/security headers also passed across UTF-8 CJK/emoji payloads, clipboard copy, all 5 frame styles, Offline Photo URI round-trip decoding, transparent PNG alpha + SVG, and Center Window `EC=H`.

The verified LF `index.html` SHA-256 is `62968af48181dc52b1ce72030bd9ecd8ca28f86a7f8f406a6e3d80f9ae78982b`.

## 2026-12-06 — download and Color Studio regression

All 16 encoder tests passed. The browser suite passed on macOS in Chromium 143, Firefox 144 and WebKit 26. It tested desktop and touch viewports, saved PNG, SVG and style JSON, and checked the Color Studio's editable hex values, mode pills and swatches. Chromium and Firefox also saved WebP. The tested WebKit build showed the PNG or SVG guidance when asked to export WebP. ZBar and OpenCV independently decoded the QR image exports.

The verified `index.html` SHA-256 is `d84e8baba41dc7df1dd324a74e92dcec1944463a166727683af8864cb2f0b444`. Headed Chrome also saved exports from this HTML with the production headers applied. On the public URLs, the smoke checks ran against the HTML then served by each host. Release verification requires matching the deployed response hash to the release asset.

Reproduce with the [browser setup](DEVELOPMENT.md#browser-regression-tests). Pass `--run-meta test-results/run-meta.json` to retain the browser version, HTML hash and matching Git revision.

## 2026-12-05 color studio UI/UX upgrade

### Verified after changes
Ran `node --test tests/qr-encoder.test.cjs` (16/16 pass) and `tests/browser-regression.py` in Chromium (16 assertion groups pass, zero uncaught page errors, zero external HTTP(S) requests).

| Verification | Result |
|---|---|
| Editable hex inputs & Finder Eye `Match` sync | Typing `1d4ed8` updates `#color1` and synced `#eyeColor`; typing `#eyeHex` unlinks; clicking `#syncEyeBtn` snaps eyes back |
| Smart mode switch & Color Palettes | Editing Secondary in Solid switches to Linear; clicking Cobalt palette updates colors without altering pattern/eyes |
| Quick swatches & contrast fixer | Foreground & clean-background swatches apply immediately; low-contrast `#fef08a` surfaces `#fixContrastBtn` and restores scannable preview (verified by ZBar & OpenCV) |
| Desktop (`1440×960`) & mobile (`390×844`) layout | Zero horizontal overflow (`scrollWidth === innerWidth`) across light/dark themes and clean-gradient controls |

## 2026-12-05 offline-photo & mobile UAT fixes

### Verified after changes
Ran `node --test tests/qr-encoder.test.cjs` (16/16 pass) and `tests/browser-regression.py` in Chromium (15 assertion groups pass, zero uncaught page errors, zero external HTTP(S) requests).

| Verification | Result |
|---|---|
| Offline Photo without a photo (`Remove → Offline Photo`) | Clears `#decodedThumb` and canvas, displays localized error across all 4 locales (`en`, `zh-Hant`, `zh-Hans`, `ja`), makes zero HTTP(S) requests |
| Offline Photo after uploading local PNG | Generates `data:image/...` URI in preview and payload with zero HTTP(S) requests |
| Same-file re-pick (`#fileInput` and `#logoFileInput`) via Playwright file chooser | Input `value` resets to `""`; consecutive picks of the identical file path fire `change` and reload cleanly |
| 390×844 mobile `1:1` zoom toggle | `documentElement.scrollWidth === innerWidth` (390px); `1:1` toggle, PNG/SVG/WebP download, and copy buttons stay within viewport bounds; toggles back off and exports valid PNG |

The mobile viewport checks ran in Chromium emulation (`390×844`). The native iOS Safari picker sheet still requires physical-device verification. Vercel and Cloudflare Pages are updated through separate snapshot deployments.

## 2026-12-02 release hardening (index.html blob 8721dccd00113c244e3080a81b954cbde63bc2ac)

### Reproduced before changes
- Restricted localStorage: boot failed with a SecurityError.
- Reset restored the decorative botanical preset; OpenCV failed to decode its 960px preview (2.1:1 estimated contrast).
- Clipboard fallback reported success even if execCommand returned false; encoding failures could leave an old graphic visible.

### Independently verified after changes
The local Chromium regression suite (Python Playwright 1.57.0, OpenCV 4.13.0.92, ZBar via pyzbar 0.1.9) completed all 13 printed assertion groups, with zero uncaught page errors.

| Verification | Result |
|---|---|
| Boot without storage stub in an opaque origin | Pass |
| Default, Reset, Scan Safe Fix, clean-mode previews | ZBar and OpenCV decode https://example.com |
| Actual 2048px PNG and WebP export | ZBar decodes original file; OpenCV decodes after resizing to 960px, but did not decode original 2048px files in the exploratory run |
| SVG export | Both decoders pass after 960px CairoSVG rasterization |
| Overflow / recovery | Clears graphic, diagnostics and preview; valid input recovers |
| Clipboard denial | Reports failure, not success |
| 8 content categories, 14 patterns, 7 eyes, 8 presets | Render without error (not all independently decoded) |
| 4 UI languages, theme, 390px viewport | Pass; no horizontal overflow |
| Local synthetic PNG upload / removal | Pass |
| Supported style JSON round-trip | Pass |

[Screenshot: desktop](images/desktop.jpg) · [Screenshot: mobile dark theme](images/mobile.jpg)

Reproduce: see [browser regression setup](DEVELOPMENT.md#browser-regression-tests) and [tests/browser-regression.py](../tests/browser-regression.py). Screenshots are actual Chromium captures at 1440×960 and 390×844, not mockups. The GitHub encoder workflow passed on the source change (run [46859778938](https://github.com/loktoto/ArtQR-Studio/actions/runs/46859778938)); this workflow checks QR structure, not external decoding.

## Earlier 2026-12-02 verification (release commit aa0027f)
- Original upload imported byte-for-byte; Git blob SHA matched the local original.
- JavaScript syntax checked with Node. Independent OpenCV decoding of 16 plain matrices (URL, text, Wi-Fi, WhatsApp × L/M/Q/H) matched 16/16.
- Local Chromium: initial decorative default failed decode; revised high-contrast photo default and clean classic sample decoded.
- Both providers deployed the same release source; Vercel authorized fetch returned HTTP 200, Cloudflare Worker deployment was active.

## Repeatable design-to-scan sample

Use a synthetic payload such as `https://example.com`; do not use actual Wi-Fi or contact details. Test **Clean Artistic QR** first using its high-contrast default, then use the bundled **Photo Fusion** sample. Keep the exported quiet zone intact.

| Export | Check before calling it a pass |
| --- | --- |
| PNG | Decode the saved file and compare the resulting text to the exact payload. |
| SVG | Open the saved vector, render or print at the intended size, then scan that output. |
| WebP | Decode the saved WebP (or scan the rendered file) and compare the exact payload. |

Record the source/deployment revision, browser, preset, format and scanner. The historical 16/16 result above covers matrix decoding only. The historical download checks do not prove that every exported format decoded. Label an unsupported format or untested scanner separately.

## Remaining checks
The contrast score estimates readability. Check final artwork with real scanners at the intended size and keep a four-module quiet zone. [DENSO WAVE's QR Code guidance](https://www.qrcode.com/en/howto/code.html)

Physical-device cameras and native mobile file pickers still need testing. Native clipboard success, cross-session storage, drag and drop, paste, accessibility compliance, and scanner handling of app-specific payloads still require validation. Style JSON stores selected design settings. See the [source licensing note](../README.md#license) for redistribution terms.
