# ArtQR Studio · 光影碼

**Design a QR code around your artwork, then take the whole editor offline.** ArtQR Studio gives designers, shops and event teams one place to blend a photo into a QR pattern, tune it for their layout and export a code that points directly to their own URL. All editing runs in the browser.

[**Open the studio**](https://artqr-studio.vercel.app/) · [**Use offline**](docs/GUIDE.md#use-the-editor-offline) · [Example gallery](docs/product/GALLERY.md) · [Documentation](docs/README.md) · [Cloudflare mirror](https://artqr-studio.pages.dev/)

[繁體中文](docs/GUIDE.md#繁體中文) · [简体中文](docs/GUIDE.md#简体中文) · [日本語](docs/GUIDE.md#日本語)

[![Browser and decoder checks](https://github.com/loktoto/ArtQR-Studio/actions/workflows/browser-tests.yml/badge.svg?branch=main)](https://github.com/loktoto/ArtQR-Studio/actions/workflows/browser-tests.yml)
[![Encoder and documentation checks](https://github.com/loktoto/ArtQR-Studio/actions/workflows/encoder-tests.yml/badge.svg?branch=main)](https://github.com/loktoto/ArtQR-Studio/actions/workflows/encoder-tests.yml)

## Photo Fusion in action

One destination, two actual exports. Photo Fusion uses the photograph throughout the QR artwork. Clean Artistic keeps the layout simple for a label, menu or sign.

| Photo Fusion | Clean Artistic |
| :---: | :---: |
| <a href="docs/images/examples/eiffel-tower-qr.png"><img src="docs/images/examples/eiffel-tower-qr.png" width="310" alt="Eiffel Tower photograph blended into a blue dotted QR code"></a> | <a href="docs/images/examples/eiffel-tower-clean.svg"><img src="docs/images/examples/eiffel-tower-clean.png" width="310" alt="Navy square QR on a warm paper background for the same Eiffel Tower destination"></a> |
| [Photo-blended PNG](docs/images/examples/eiffel-tower-qr.png) | [Clean SVG](docs/images/examples/eiffel-tower-clean.svg) · [Clean PNG](docs/images/examples/eiffel-tower-clean.png) |

Both designs encode the [official Eiffel Tower website](https://www.toureiffel.paris/en). Photo by NYC-Man2026, adapted for the fused QR. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · [Original photo, settings and decoder results](docs/product/GALLERY.md)

[Desktop workspace](docs/images/screenshots/desktop.jpg) · [Mobile preview](docs/images/screenshots/mobile.jpg)

## Where ArtQR Studio wins

| Your job | What you get with ArtQR Studio | What the alternative does well |
| --- | --- | --- |
| **Make a photograph part of the QR** | Edit the crop, palette, opacity and QR geometry yourself. The photo workflow is free and the saved code points directly to your destination. | AriaQR offers paid picture codes with automated scan verification and editable links. [AriaQR](https://ariaqr.com/artistic-qr-code-generator) |
| **Finish the design without internet** | Save one HTML file. Open it offline, import a photo, and export PNG or SVG. CI tests that exact workflow and checks for zero HTTP(S) requests. | PrivBay offers browser-local halftone PNGs with automatic on-device decoding. [PrivBay](https://privbay.com/qr-code-with-image/) |
| **Deliver a reusable artwork file** | Make a clean vector QR or export a photo-blended design from the same workspace. Choose SVG, PNG up to 4096 px, or WebP where supported. | QRCode Monkey offers logo and shape customization for SVG, with EPS and PDF for classic codes. [QRCode Monkey](https://www.qrcode-monkey.com/) |
| **Keep control of a printed link** | Encode your own published URL. The saved code can be scanned independently of ArtQR Studio hosting. | Bitly offers scan analytics and can redirect a printed code to a new destination. [Bitly](https://bitly.com/pages/products/qr-codes/) |

[Compare six QR tools by workflow](docs/product/COMPARISON.md)

## Make your first QR

1. Open **Content** and enter a URL, Wi-Fi login, vCard, WhatsApp link, email, phone/SMS or text.
2. Choose **Photo Fusion** or **Clean Artistic**. Start with a preset or set your own patterns, colors and finder corners.
3. Export and scan the saved file at its intended size. Use **Scan-Safe Fix** to restore high contrast and a four-module quiet zone while retaining your content and photo.

## What we used

| Piece | How it works |
| --- | --- |
| **One offline HTML file** | HTML, CSS and vanilla JavaScript. The UTF-8 encoder, translations, controls and sample artwork are bundled into one file with zero application runtime dependencies. [Architecture](docs/DEVELOPMENT.md#architecture) |
| **Two renderers** | Canvas 2D previews artwork and supplies PNG and WebP. The SVG renderer writes vector QR paths with the same finder geometry and embeds the photograph when used. Browser Blob downloads save files locally. [Source map](docs/DEVELOPMENT.md#structure) |
| **Output tested with decoders** | Node’s test runner checks encoder structure. Playwright exercises the editor, resvg rasterizes SVG, and ZBar and OpenCV decode saved output. ZBar checks 784 default-tuning style combinations for a sample URL. [Testing](docs/TESTING.md) |
| **Reproducible static releases** | GitHub Actions records the tested browser, revision and HTML SHA-256. Vercel and Cloudflare Pages serve the standalone editor with explicit security headers. [Release guide](docs/RELEASING.md) |

The preview score estimates contrast and quiet-zone quality. Verify the saved artwork with the scanner and size you expect people to use. [Read the coverage and limits](docs/TESTING.md)

## Repository map

| Find | Path |
| --- | --- |
| The entire application | [`index.html`](index.html) |
| User guide, product comparisons and real exports | [`docs/`](docs/README.md) |
| Encoder, documentation and browser checks | [`tests/`](tests/) |
| CI, issue forms and PR template | [`.github/`](.github/) |
| Release and support | [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Support](docs/support/README.md) |

## License

The editor is free to use. Ask the repository owner for permission before redistributing the source.
