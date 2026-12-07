# Testing and evidence

[Documentation](README.md) · [Run the tests](DEVELOPMENT.md#testing) · [Release guide](RELEASING.md)

## v2.5.0 candidate

The browser suite passed in Windows Chromium 158 and WebKit 27.2. ZBar decoded all 784 default-tuning combinations in each browser, plus all 784 at a 390 px Chromium touch viewport. The candidate HTML SHA-256 is `ffde95eca586cfc2815c1f4320a7059950e04a7d867f64300380dc583609ccbd`. [GitHub browser checks](https://github.com/loktoto/ArtQR-Studio/actions/runs/47775829819)

The [example gallery](product/GALLERY.md) documents how each saved Eiffel Tower export was verified. ZBar and ZXing-C++ decoded the Photo Fusion PNG at widths down to 256 px. OpenCV missed this particular styled export, and independently decoded the Clean Artistic PNG and rasterized SVG.

## What the suite checks

| Check | Scope |
| --- | --- |
| Documentation | Node checks relative links, section anchors and image paths in the README, guides and contribution templates |
| QR encoder | 16 cases across four payload samples and four error-correction levels |
| Full style matrix | ZBar decodes `https://example.com` from the Photo Fusion preview for 8 presets × 14 module patterns × 7 finder styles, starting with the bundled photo and default tuning |
| Downloads | ZBar and OpenCV decode saved 1024, 2048 and 4096 px PNGs, representative vector SVGs and WebP when its encoder is available. Transparent PNG and SVG checks cover the Dots and Heart finder styles over white. |
| Standalone editor | A fresh offline browser opens a copy of the single HTML file, imports a local photo and saves PNG and SVG. ZBar and OpenCV decode both files and the test checks for zero HTTP(S) requests. |
| Locale and layout | Four locale labels at 320, 390, 430 and 900 CSS px, with Reset visible. The 390 px touch flow also covers theme changes, 1:1 zoom and exports. |
| Editing and recovery | Color Studio inputs and buttons, palettes, contrast repair, repeated photo and logo selection, style JSON, storage-denied boot, clipboard denial and recovery after invalid input |
| Privacy | No unexpected HTTP(S) requests during the test flows |

CI records the size and SHA-256 of the tested HTML, the browser and its version, and the Git revision when the HTML matches the checkout. [Browser workflow](https://github.com/loktoto/ArtQR-Studio/actions/workflows/browser-tests.yml)

## Scheduled UAT

The [Scheduled UAT workflow](../.github/workflows/scheduled-uat.yml) is configured for the lightweight core browser check at minutes 5, 10, 15, 20, 25, 30, 35, 40, 45, 50 and 55 of every hour. The full regression is configured for the top of each hour, and either suite can also be selected through `workflow_dispatch`. GitHub schedules run only from the default branch and may be delayed or dropped during high load, so this schedule starts only after merge; see [GitHub's schedule-event documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule). Core logs, screenshots on failure, and full-suite logs are uploaded from `scheduled-results/`; the existing `test-results/` evidence is not overwritten.

The core check uses a finite three-journey rotation based on the five-minute UTC slot: `content-export` exercises URL entry plus PNG/SVG downloads, `style-correction` changes preset/pattern/finder style and all four error-correction levels, and `recovery-responsive` exercises invalid-input clearing, recovery, locale changes and compact layout. It runs one of those actual operation journeys (not just a run-ID payload variation) at 1440×960 desktop, 390×844 touch and 320×720 compact viewports. The hourly full job selects the matching journey from the three-hour UTC cycle, then runs the Node checks and the complete `browser-regression.py`; across one three-hour cycle the rotated journeys plus the full regression cover the existing QR, style, error-correction, export, offline, locale and recovery cases. `SCHEDULED_JOURNEY` can override the slot locally for deterministic debugging.

These are Playwright-emulated CSS viewports in Chromium, not physical phones and not every desktop browser. The `has_touch`/`is_mobile` flags simulate a 390 px touch context only; native camera scanning, device pixel ratios, keyboards, real touch hardware, mobile OS file pickers and Firefox/WebKit still require separate testing on actual devices/browsers. The payload is never navigated: it uses `example.com` only as a safe encoded string.

## Release history

- **2026-12-07.** The original UAT counted 240 failed style combinations. A same-revision Windows Chromium retest reproduced all 224 Dots and Heart failures. The fix keeps a continuous locator ring and core in all seven styles and shares the geometry between Canvas and SVG. [Original QR readability report](https://github.com/loktoto/ArtQR-Studio/issues/13)
- **2026-12-07.** The transparent-SVG fix was verified in Windows Chromium. Extended checks covered UTF-8 CJK and emoji, clipboard copy, frames, Offline Photo URI decoding and center-window error correction. [Source revision](https://github.com/loktoto/ArtQR-Studio/commit/a0b54bb93e64e817eac41fb017c7d26139cdecef)
- **2026-12-06.** The download and Color Studio regression passed in Chromium, Firefox and WebKit on macOS. The checked WebKit build showed the PNG or SVG guidance for WebP. [Source revision](https://github.com/loktoto/ArtQR-Studio/commit/108ea0fb5b06971b68fc3868dd7aac39a0127d8b)

## Verify before publishing

Use a non-sensitive payload and scan your saved PNG, SVG or WebP with real devices at the intended print or display size. Check that the decoded text matches the original. Test transparent exports against the background they will actually appear on and preserve a four-module quiet zone. [DENSO WAVE guidance](https://www.qrcode.com/en/howto/code.html)

The preview score estimates contrast and quiet-zone quality. The matrix covers one payload and the default tuning, and the other checks cover representative exports. Readability still varies with the image, custom settings, export size and scanner. Native mobile cameras and file pickers require physical-device checks. Follow the [release guide](RELEASING.md) to verify the same reviewed HTML on both hosts.
