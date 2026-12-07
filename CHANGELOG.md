# Changelog

## 2026-12-07 — v2.5.0 release candidate

- Keep the locator ring and center continuous in all seven finder styles. Dots, Star and Heart use accents inside the dark core. Canvas and SVG share the same finder geometry.
- Give the mobile language selector enough room for all four labels. Put Scan-Safe Fix and final-scan guidance next to the preview.
- Check the full preset, pattern and finder matrix with ZBar and independently decode the formerly failing finder styles in saved exports.
- Add a documentation index, a source map and a sourced product comparison.

### Earlier v2.5.0 release preparation

- Fix transparent SVG exports (`cleanCanvas === 'transparent'`) so finder eyes emit hollow `fill-rule="evenodd"` cutouts instead of solid 7×7 blocks, and match asymmetric `leaf` finder-eye radii (and `fitted` blend arrays) in vector SVG output.
- Extend `tests/browser-regression.py` to decode exported transparent SVG files via ZBar and OpenCV.
- Use a shared Blob download path for PNG, SVG, WebP and style JSON. Retain the generated URL while the browser starts the download.
- Explain when a browser cannot encode WebP. PNG and SVG remain available in that browser.
- Expand desktop and touch regression coverage for saved exports and the Color Studio. Record the tested HTML hash and Git revision in the test evidence.
- Add GitHub issue and pull request templates, refresh the screenshots, and document release verification.

## 2026-12-05 — color studio UI/UX upgrade

- Replace static hex labels with editable hex inputs (`#c1Hex`, `#c2Hex`, `#eyeHex`, `#bg1Hex`, `#bg2Hex`) supporting 3- and 6-digit hex entry, live validation, and Enter/blur normalization.
- Add visual Color Mode pills (`Solid`, `Linear`, `Radial`, `Aurora`, `Photo`), a live gradient + finder-eye preview bar, contrast badge, and 1-click scan-safe contrast fixer (`#fixContrastBtn`).
- Add 8 curated 1-click QR Color Palettes (recoloring without overwriting pattern, eyes, or frame), 12 foreground quick swatches, 8 clean-background quick swatches, and a Finder Eye `Match` sync toggle (`#syncEyeBtn`) with smart mode switching when editing Secondary.
- Extend `tests/browser-regression.py` to cover all Color Studio interactions on desktop and 390px mobile viewports.

## 2026-12-05 — offline photo validation & mobile UAT fixes

- Remove `https://example.com` placeholder from `compressPhotoToBudget()`; show localized validation errors in all four locales and clear stale previews without making HTTP(S) requests when Offline Photo has no source image.
- Constrain mobile workspace grid tracks (`minmax(0, 1fr)` / `min-width: 0`) so toggling 1:1 zoom scrolls inside `.viewport` without widening the page or pushing toolbar/export buttons off-screen.
- Reset `fileInput` and `logoFileInput` values after selection (and on photo removal) so re-picking the same file reloads properly.
- Extend `tests/browser-regression.py` to cover external-request monitoring, missing-photo validation across locales, same-file re-pick via file chooser, and 390px mobile 1:1 zoom toggle + export.

## 2026-12-02 — release hardening

- Tolerate denied browser storage; language and theme continue to work for the session.
- Reset and Scan Safe Fix share a high-contrast preset with a four-module quiet zone; retain the selected content and image.
- Clear invalid/stale previews and diagnostics; report real clipboard failure.
- Explicitly label diagnostic contrast as an estimate; improve Simplified Chinese locale detection.
- Add reproducible browser regression tests, independent image-export decoding, and actual desktop/mobile screenshots.

## 2026-12-02 — initial hosted release

- Import standalone ArtQR Studio and publish Vercel primary / Cloudflare mirror.
- Add multilingual documentation, support links, QR smoke tests, security headers and contribution guide.
