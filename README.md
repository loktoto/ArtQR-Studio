<div align="center">

# ArtQR Studio · 光影碼

**Make a QR code that looks like it belongs in your design.**

Create artistic QR codes for posters, menus, invitations and packaging. Everything runs in your browser: no account, no server-side photo upload and no build step.

[![Open studio](https://img.shields.io/badge/OPEN-STUDIO-2E6F56?style=for-the-badge)](https://artqr-studio.vercel.app/)
[![Cloudflare mirror](https://img.shields.io/badge/CLOUDFLARE-MIRROR-F38020?style=for-the-badge)](https://artqr-studio.pages.dev/)
[![Offline editor](https://img.shields.io/badge/OFFLINE-SINGLE%20HTML-34495E?style=for-the-badge)](#quick-start)

[English](#quick-start) · [繁體中文](docs/GUIDE.md#繁體中文) · [简体中文](docs/GUIDE.md#简体中文) · [日本語](docs/GUIDE.md#日本語) · [Support](#support-the-project)

</div>

## Design → scan → export

| ① Pick a payload | ② Make it yours | ③ Verify the export |
| --- | --- | --- |
| Start with a URL, Wi-Fi login, contact card or plain text. | Try a preset, change the pattern and colors, or blend in a local photo. | Export SVG for print or PNG/WebP for digital use, then scan the exported file with a real camera. |

[Open the studio](https://artqr-studio.vercel.app/) · [Get the single-file offline editor](index.html)

## See it in action

![ArtQR Studio desktop with the Color Studio controls and live Photo Fusion QR preview](docs/images/desktop.jpg)

[View mobile dark-mode preview](docs/images/mobile.jpg) · [Read the complete verification log](docs/TESTING.md)

> Scan Safe Fix and Reset restore a high-contrast, four-module quiet-zone style without changing your content or photo. Always scan final exports before sharing or printing.

## Pick a design mode

| Mode | Best for |
| --- | --- |
| **Photo Fusion QR** | Blend a photograph into the QR artwork for posters, invitations and packaging. |
| **Clean Artistic QR** | Create standalone stylized QR codes with solid, gradient or transparent backgrounds. |
| **Offline Photo payload** | Compress a small image into the QR data itself; requires compatible readers and has severe capacity limits. |

### Editor capabilities

| Feature | Details |
| --- | --- |
| Content | URL, Wi-Fi, vCard, WhatsApp, email, phone/SMS, text, offline photo |
| Design | 14 module patterns, 7 finder-eye designs, 8 presets, 4 generated sample photos |
| Photo tools | Upload, drag/drop, paste, crop/pan, zoom, opacity, filters and palette extraction |
| Customization | Color modes, backgrounds, center text/logo, frames, technical QR settings |
| Preview | Live canvas, scan simulation, contrast/quiet-zone health estimate |
| Export | PNG (1024/2048/4096 px width), SVG, WebP on supported browsers, clipboard and style JSON import/export |
| Interface | Responsive workspace, light/dark themes and four UI languages |

## Quick start

1. [Open ArtQR Studio](https://artqr-studio.vercel.app/).
2. Choose **Content** and enter a URL, text or other supported payload.
3. Choose **Style & Photo**. Use a sample or your own image; choose Photo Fusion or Clean Artistic mode.
4. Tune patterns, eyes and colors; use **Scan Optimization** if needed.
5. Export PNG, SVG or WebP. **Scan the exported file with a real camera before sharing or printing.**

For offline use, open [index.html](index.html) on GitHub, choose **Download raw file**, and open the saved HTML in your browser. Some clipboard features require HTTPS or localhost.

## How it works

```mermaid
flowchart LR
 A[Content input] --> B[UTF-8 QR encoding]
 B --> C[QR matrix and error correction]
 D[Local photo and style] --> E[Canvas / SVG renderer]
 C --> E
 E --> F[Preview and health estimate]
 E --> G[PNG / SVG / WebP export]
```

The self-contained HTML includes CSS, a JavaScript QR encoder, procedural sample images, Canvas rendering, SVG generation and translations. Images and payloads are processed in the browser; the app has no upload API or database. Hosting providers may retain ordinary access logs. Offline use means saving the HTML locally, not a guaranteed service-worker cache.

## Development and tests

No build step or runtime dependencies. Run `node --test tests/qr-encoder.test.cjs` for the encoder smoke tests. The [browser regression suite](tests/browser-regression.py) checks real exports using ZBar and OpenCV, storage-denied boot, clipboard failure, mobile layout and key workflows. See [developer setup](docs/DEVELOPMENT.md#browser-regression-tests).

[![Browser regression](https://github.com/loktoto/ArtQR-Studio/actions/workflows/browser-tests.yml/badge.svg?branch=main)](https://github.com/loktoto/ArtQR-Studio/actions/workflows/browser-tests.yml)
[![QR encoder tests](https://github.com/loktoto/ArtQR-Studio/actions/workflows/encoder-tests.yml/badge.svg?branch=main)](https://github.com/loktoto/ArtQR-Studio/actions/workflows/encoder-tests.yml)

## Documentation

| Resource | Purpose |
| --- | --- |
| [Multilingual guide](docs/GUIDE.md) | English, 繁體中文, 简体中文, 日本語 |
| [Developer & deployment guide](docs/DEVELOPMENT.md) | Local server, static hosting and architecture |
| [Testing & limitations](docs/TESTING.md) | Actual verification and remaining checks |
| [Release guide](docs/RELEASING.md) | Package an exact Git revision and verify deployments |
| [Changelog](CHANGELOG.md) | Changes by date |
| [Contributing](CONTRIBUTING.md) | Issues, changes, translations |
| [Security](SECURITY.md) | Report vulnerabilities privately |
| [Support](docs/support/README.md) | Voluntary donations |

## Privacy and QR reliability

Scan health is a **heuristic**, not a decoder or certification. Strong contrast, square finder eyes, sufficient quiet zone and error correction improve readability but artistic elements may still interfere. Test each final export on more than one scanner, especially before printing. QR content is readable by anyone who scans it; avoid encoding secrets unless that is intended. The offline-photo format is not universally supported.

## Support the project

If ArtQR Studio is useful, star the repository, report bugs, suggest translations or voluntarily support development.

☕ **[Buy me a coffee — voluntary support](docs/support/README.md)** via PayMe, FPS, Binance Pay or network-specific crypto. Donations never unlock features.

## License

The application is available to use online without a fee. A source-code redistribution license has not yet been confirmed by the repository owner; public availability alone does not grant redistribution rights.

---

<div align="center">

Made for designers, small businesses, creators and everyone who needs a better-looking QR code.

[Open studio](https://artqr-studio.vercel.app/) · [Report an issue](https://github.com/loktoto/ArtQR-Studio/issues/new)

</div>
