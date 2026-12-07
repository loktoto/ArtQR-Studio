# ArtQR Studio · 光影碼

**Blend your own photo into a QR code.** ArtQR Studio is a free browser editor for posters, menus, packaging and invitations. Your photos and QR content stay on your device during editing. Save the editor as a single HTML file to use it offline.

[Open ArtQR Studio](https://artqr-studio.vercel.app/) · [Offline HTML](index.html) · [Documentation](docs/README.md) · [Cloudflare mirror](https://artqr-studio.pages.dev/)

[繁體中文](docs/GUIDE.md#繁體中文) · [简体中文](docs/GUIDE.md#简体中文) · [日本語](docs/GUIDE.md#日本語)

[![Browser regression](https://github.com/loktoto/ArtQR-Studio/actions/workflows/browser-tests.yml/badge.svg?branch=main)](https://github.com/loktoto/ArtQR-Studio/actions/workflows/browser-tests.yml)
[![Encoder and documentation checks](https://github.com/loktoto/ArtQR-Studio/actions/workflows/encoder-tests.yml/badge.svg?branch=main)](https://github.com/loktoto/ArtQR-Studio/actions/workflows/encoder-tests.yml)

## Photo Fusion in action

| Original photograph | QR exported from ArtQR Studio |
| :---: | :---: |
| <img src="docs/images/examples/eiffel-tower-photo.jpg" width="250" alt="Daytime photograph of the Eiffel Tower from the Champ de Mars"> | <img src="docs/images/examples/eiffel-tower-qr.png" width="312" alt="Blue QR code blending the Eiffel Tower photo into its dot pattern, captioned Explore the Eiffel Tower"> |

ZBar and ZXing-C++ decoded the saved code at 256 px wide. [Full-size PNG](docs/images/examples/eiffel-tower-qr.png) · [Official Eiffel Tower website](https://www.toureiffel.paris/en) · [Decoder results](docs/TESTING.md#v250-candidate)

Photo by NYC-Man2026, cropped and blended for the QR. [Original photograph](https://commons.wikimedia.org/wiki/File:Eiffel_Tower_from_the_Champ_de_Mars_under_a_clear_blue_sky,_Paris.jpg) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## Why use ArtQR Studio?

- **Make the code fit your artwork.** Blend a photo through the QR pattern, adjust crop and opacity, and choose from 14 module patterns, seven finder styles and eight presets.
- **Work offline and keep direct destinations.** The editor and sample images fit in one HTML file. URL codes encode the destination you enter and scan independently of ArtQR Studio hosting.
- **Take the asset into any layout.** Export PNG up to 4096 px wide, SVG with vector QR geometry, or WebP on supported browsers. Save and reapply design settings using style JSON.

| If you need… | How the tools fit |
| --- | --- |
| A logo QR in common print formats | QRCode Monkey offers custom logos, colors and shapes with SVG, EPS and PDF exports. ArtQR Studio adds an integrated photo editor and an offline workflow. [QRCode Monkey](https://www.qrcode-monkey.com/) |
| A QR inside a design template | Canva puts QR generation inside its design editor. ArtQR Studio creates a standalone QR asset for a layout you already have. [Canva](https://www.canva.com/qr-code-generator/) |
| A photo code with built-in scan verification | AriaQR checks its image-based codes with decoders before download and offers editable short links. ArtQR Studio offers free, offline photo editing and direct static destinations. [AriaQR](https://ariaqr.com/artistic-qr-code-generator) |
| Scan analytics or a destination you can change after printing | Bitly offers reporting and editable destinations. ArtQR Studio creates static codes. Generate a fresh code to change the encoded destination. [Bitly](https://bitly.com/pages/products/qr-codes/) |

## Make your first code

1. Open **Content** and enter a URL, Wi-Fi login, vCard, WhatsApp, email, phone/SMS or text.
2. Open **Style & Photo**, choose **Photo Fusion** or **Clean Artistic**, and adjust the design.
3. Export the file and scan it at its intended size. **Scan-Safe Fix** restores a high-contrast design with a four-module quiet zone while keeping your content and photo.

| Desktop workspace | Mobile preview |
| :---: | :---: |
| <a href="docs/images/screenshots/desktop.jpg"><img src="docs/images/screenshots/desktop.jpg" width="590" alt="Desktop Color Studio with finder styles and live Photo Fusion preview"></a> | <a href="docs/images/screenshots/mobile.jpg"><img src="docs/images/screenshots/mobile.jpg" width="170" alt="Dark mobile preview with scan diagnostics and export controls"></a> |

For offline use, open [index.html](index.html) on GitHub, choose **Download raw file**, and open the saved HTML in your browser. Some clipboard features require HTTPS or localhost. Photo-based SVGs can contain embedded raster imagery. The separate Offline Photo payload mode embeds a small image in the code and requires a compatible reader.

## What we built

| Achievement | Evidence |
| --- | --- |
| **One self-contained editor.** A UTF-8 QR encoder, Canvas and SVG renderers, bundled photos, and four interface languages. | [Architecture and source map](docs/DEVELOPMENT.md#architecture) |
| **Tests that decode the output.** ZBar checks all 784 preset, pattern and finder combinations in the documented sample. Independent decoders also check representative saved exports. | [Testing and decoder results](docs/TESTING.md) |
| **Reproducible releases.** CI records the tested HTML hash and revision. The release guide covers packaging, checking both hosts and rollback. | [Release guide](docs/RELEASING.md) · [Changelog](CHANGELOG.md) |

The scan score estimates contrast and quiet-zone quality. Verify the saved artwork with a real scanner before sharing or printing. Anyone who scans a QR can read its payload. Hosting providers may retain ordinary access logs.

## Project links

[Documentation](docs/README.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Support](docs/support/README.md)

## License

The editor is free to use. Ask the repository owner for permission before redistributing the source.
