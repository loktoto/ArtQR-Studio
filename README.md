# ArtQR Studio · 光影碼

**Turn your own artwork into a QR code, right in your browser.** Blend a photo into the QR pattern for a poster, menu or invitation, or make a clean code that matches your brand. ArtQR Studio is free to use and needs no account. Your artwork and QR content stay on your device during editing.

[Open ArtQR Studio](https://artqr-studio.vercel.app/) · [Offline HTML](index.html) · [Documentation](docs/README.md) · [Cloudflare mirror](https://artqr-studio.pages.dev/)

[繁體中文](docs/GUIDE.md#繁體中文) · [简体中文](docs/GUIDE.md#简体中文) · [日本語](docs/GUIDE.md#日本語)

## Photo Fusion in action

| Original photo | QR exported from ArtQR Studio |
| --- | --- |
| <img src="docs/images/eiffel-tower-photo.jpg" width="250" alt="Daytime photograph of the Eiffel Tower from the Champ de Mars"> | <img src="docs/images/eiffel-tower-qr.png" width="312" alt="Blue artistic QR code that blends the Eiffel Tower photo into its dot pattern and reads Explore the Eiffel Tower"> |

The saved code opens the official Eiffel Tower website. ZBar and ZXing recovered the URL from the PNG and from a 256 px copy. [Full-size QR](docs/images/eiffel-tower-qr.png) · [Destination](https://www.toureiffel.paris/en) · [Desktop editor](docs/images/desktop.jpg) · [Mobile editor](docs/images/mobile.jpg)

Photo by NYC-Man2026, cropped and blended for the QR. [Original photo](https://commons.wikimedia.org/wiki/File:Eiffel_Tower_from_the_Champ_de_Mars_under_a_clear_blue_sky,_Paris.jpg) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

## Why use ArtQR Studio?

- **Use your own artwork.** Photo Fusion blends an image throughout the QR pattern. Control its crop, opacity and palette alongside 14 patterns, seven finder styles and eight presets.
- **Keep the editing workflow local.** The editor and its sample images fit in one HTML file. Save it for offline use. URL codes encode the destination directly and scan independently of ArtQR Studio hosting.
- **Export artwork for your design tools.** Save PNG up to 4096 px wide, SVG with vector QR geometry, or WebP on supported browsers. Save and reapply design settings with style JSON. Photo-based SVGs may contain embedded raster imagery.

| If you need… | How the tools fit |
| --- | --- |
| A logo QR in common print formats | QRCode Monkey offers custom logos, colors and shapes and exports SVG, EPS and PDF. ArtQR Studio adds an integrated photo editor and an offline workflow. [QRCode Monkey](https://www.qrcode-monkey.com/) |
| A QR inside a design template | Canva puts QR generation inside its design editor. ArtQR Studio creates a standalone QR asset for use in a layout you already have. [Canva](https://www.canva.com/qr-code-generator/) |
| A photo-based code with built-in scan verification | AriaQR offers image-based codes, checks them with decoders before download and uses editable short links. ArtQR Studio offers free, offline photo editing and direct static destinations. [AriaQR](https://ariaqr.com/artistic-qr-code-generator) |
| Scan analytics or destinations you can change after printing | Bitly offers scan reporting and editable destinations. ArtQR Studio creates static codes. To change the encoded destination, generate a fresh code. [Bitly](https://bitly.com/pages/products/qr-codes/) |

## Make your first code

1. Open **Content** and enter a URL, Wi-Fi login, vCard, WhatsApp, email, phone/SMS or text.
2. Open **Style & Photo** and choose **Photo Fusion** or **Clean Artistic**. Start from a preset or adjust the design yourself.
3. Export the file and scan it at its intended size before sharing or printing. **Scan-Safe Fix** restores a high-contrast design with a four-module quiet zone while keeping your content and photo.

To work offline, save [index.html](https://raw.githubusercontent.com/loktoto/ArtQR-Studio/main/index.html) and open it in a browser. Some clipboard features require HTTPS or localhost. The separate Offline Photo payload mode embeds a small image in the QR itself and requires a compatible reader.

## What we built

| Achievement | Evidence |
| --- | --- |
| **Standalone editor** with a UTF-8 QR encoder, Canvas and SVG renderers, bundled samples, four UI languages and light and dark themes | [Source map](docs/DEVELOPMENT.md#structure) |
| **Automated tests that decode actual output.** ZBar checks the full 8 × 14 × 7 design matrix for a sample URL. ZBar and OpenCV also check representative downloaded exports. | [Verification and limits](docs/TESTING.md) · [Browser CI](https://github.com/loktoto/ArtQR-Studio/actions/workflows/browser-tests.yml) · [Encoder CI](https://github.com/loktoto/ArtQR-Studio/actions/workflows/encoder-tests.yml) |
| **Reproducible release procedure.** CI records the tested HTML hash and revision. The release guide covers packaging, verifying both hosts and rollback. | [Release guide](docs/RELEASING.md) · [Changelog](CHANGELOG.md) |

The scan score estimates contrast and quiet-zone quality. Always verify the final artwork with a real scanner. Anyone who scans a QR can read the encoded content. The editor has no upload API or database, and hosting providers may retain ordinary access logs.

## Project links

[Documentation](docs/README.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Support](docs/support/README.md)

## License

The editor is free to use. Ask the repository owner for permission before redistributing the source.
