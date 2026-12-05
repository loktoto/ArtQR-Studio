# Changelog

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
