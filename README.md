<h1 align="center">ArtQR Studio · 光影碼</h1>

<p align="center"><strong>Make the artwork the QR code.</strong><br>Free, private, offline-ready QR design studio — no account, no installation, no artwork uploads.</p>

<p align="center">
  <a href="https://artqr-studio.vercel.app/"><strong>Open ArtQR Studio →</strong></a> ·
  <a href="https://raw.githubusercontent.com/loktoto/ArtQR-Studio/main/index.html">Save offline HTML</a> ·
  <a href="https://artqr-studio.pages.dev/">Mirror</a> ·
  <a href="docs/README.md">Docs</a>
</p>

<p align="center">
  <a href="https://github.com/loktoto/ArtQR-Studio/actions/workflows/browser-tests.yml"><img src="https://github.com/loktoto/ArtQR-Studio/actions/workflows/browser-tests.yml/badge.svg" alt="Browser regression"></a>
  <a href="https://github.com/loktoto/ArtQR-Studio/actions/workflows/encoder-tests.yml"><img src="https://github.com/loktoto/ArtQR-Studio/actions/workflows/encoder-tests.yml/badge.svg" alt="QR encoder and repository checks"></a>
</p>

<p align="center"><a href="docs/GUIDE.md#繁體中文">繁體中文</a> · <a href="docs/GUIDE.md#简体中文">简体中文</a> · <a href="docs/GUIDE.md#日本語">日本語</a></p>

## Photo Fusion in action

| Original artwork | Real QR exported from ArtQR Studio |
| :---: | :---: |
| <img src="docs/images/examples/eiffel-tower-photo.jpg" width="260" alt="Original Eiffel Tower photograph"> | <img src="docs/images/examples/eiffel-tower-qr.png" width="300" alt="Blue Eiffel Tower photo-fusion QR code"> |

**Your photo becomes part of the code, not just a logo pasted in the middle.** The example opens the official Eiffel Tower website; ZBar and ZXing-C++ decoded the saved PNG even at 256 px. [Full-size QR](docs/images/examples/eiffel-tower-qr.png) · [Test evidence](docs/TESTING.md) · [Destination](https://www.toureiffel.paris/en).

Photo by NYC-Man2026, cropped and blended. [Original photograph](https://commons.wikimedia.org/wiki/File:Eiffel_Tower_from_the_Champ_de_Mars_under_a_clear_blue_sky,_Paris.jpg) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Why use ArtQR Studio?

| Your advantage | What you get |
| --- | --- |
| **Artwork-first design** | Blend an entire photo into the QR pattern, with crop, opacity, filters, gradients and palette controls. Choose from 8 presets, 14 module patterns and 7 finder styles. |
| **Privacy by architecture** | Edit images and encode QR content in your browser. No image upload API, database or runtime CDN dependency. |
| **Real offline ownership** | Save one HTML file and keep generating codes even without internet or the hosted studio. No account, package manager or installation. |
| **No redirect lock-in** | URL codes encode your destination directly; scans do not depend on ArtQR Studio being online. |
| **A complete, free design workflow** | Export PNG up to 4096 px, SVG with vector QR geometry, and WebP on supported browsers. Save reusable style JSON, without a subscription. |
| **Designed with readability in mind** | Scan feedback, one-click Scan-Safe Fix, and independently decoded regression fixtures provide concrete checks, not just attractive previews. |

### Where we win

- **Compared with server-generated tools:** QRCode Monkey states it caches QR images on its server for 24 hours ([source](https://www.qrcode-monkey.com/en/?lang=en)). ArtQR Studio's editor instead runs locally, including photo processing and export.
- **Compared with QR styling SDKs:** you can create, tune and export artwork immediately without writing integration code or installing an npm library ([example SDK](https://github.com/kozakdenys/qr-code-styling)).
- **Compared with managed dynamic-link workflows:** direct static destinations avoid dependence on a QR redirect provider. No scan account or recurring service is required to keep your printed URL code usable ([dynamic-link model](https://bitly.com/pages/products/analytics/)).

These are specific workflow advantages, not a claim that other tools lack every feature. Static destinations cannot be edited after printing; generate a new code to change one. We do not sell scan analytics.

## The studio

<table>
<tr><td align="center"><strong>Desktop — full design workspace</strong></td><td align="center"><strong>Mobile — touch-friendly editor</strong></td></tr>
<tr><td><a href="docs/images/screenshots/desktop.jpg"><img src="docs/images/screenshots/desktop.jpg" width="640" alt="ArtQR Studio desktop editor with QR preview and design controls"></a></td><td><a href="docs/images/screenshots/mobile.jpg"><img src="docs/images/screenshots/mobile.jpg" width="220" alt="ArtQR Studio mobile editor"></a></td></tr>
</table>

### Creative controls

| Content | Design | Output |
| --- | --- | --- |
| URL, text, Wi-Fi, vCard | Photo Fusion or Clean Artistic | PNG · SVG · WebP |
| WhatsApp, email, phone/SMS | 8 presets · 14 patterns · 7 finder styles | Up to 4096 px PNG |
| Offline Photo payload (limited reader support) | Color Studio, logo, frames, quiet zone, error correction, mask | Reusable style JSON |

## Get started in seconds

1. [Open the studio](https://artqr-studio.vercel.app/) or save the [standalone HTML](https://raw.githubusercontent.com/loktoto/ArtQR-Studio/main/index.html) and open it in your browser.
2. Enter your content, choose Photo Fusion or Clean Artistic, and customize your artwork.
3. Export the QR code and scan the saved file at its intended display or print size.

Use **Scan-Safe Fix** for a high-contrast design with a four-module quiet zone, while retaining the content and photo. Some clipboard features need HTTPS or localhost. Photo-based SVGs may include raster imagery; style JSON does not back up the photo itself.

## Engineering behind the studio

| Technology | Why it matters |
| --- | --- |
| HTML5, CSS, vanilla JavaScript | One portable, self-contained application; no build or runtime package installation. |
| UTF-8 QR encoder | Local payload encoding, with four error-correction levels. |
| Canvas 2D, SVG and browser Blob downloads | Raster and vector output paths with shared finder geometry. |
| Node.js test runner | 16 encoder cases across payloads and error-correction levels, plus repository documentation checks. |
| Python, Playwright, ZBar, OpenCV | Browser regression and independent decoding of generated artwork and representative downloads. |
| GitHub Actions | Automated checks and browser artifacts recording the tested HTML hash and revision. |
| Vercel and Cloudflare Pages | Static hosting with explicit security headers; no application backend. |

### Evidence, not just claims

- **784 design combinations:** 8 × 14 × 7 combinations decoded by ZBar in the documented v2.5.0 candidate runs using a sample URL and default tuning.
- **Cross-browser and mobile coverage:** recorded desktop Chromium/WebKit and touch viewport testing; see the exact versions and coverage in [Testing](docs/TESTING.md).
- **Release integrity:** reviewed revision, downloadable HTML, SHA-256 checksums and verification procedure for both hosts. [Release guide](docs/RELEASING.md).

The scan score estimates contrast and quiet-zone quality, not a guarantee. Verify every final QR on a real scanner. Anyone scanning a code can read its payload; hosting providers may retain ordinary access logs.

## Explore the repository

```text
ArtQR-Studio/
├── index.html          # Complete offline-ready application
├── docs/
│   ├── GUIDE.md        # User guide in four languages
│   ├── DEVELOPMENT.md  # Architecture, source map and local setup
│   ├── TESTING.md      # Coverage, decoder evidence and limitations
│   ├── RELEASING.md    # Packaging, hosting and rollback
│   ├── images/
│   │   ├── examples/    # Original artwork and actual QR exports
│   │   └── screenshots/ # Desktop and mobile UI captures
│   └── support/        # Optional support
├── tests/              # Encoder and browser regression
├── .github/            # CI and contribution templates
├── _headers            # Cloudflare Pages security headers
└── vercel.json         # Vercel security headers
```

[Full documentation](docs/README.md) · [Development](docs/DEVELOPMENT.md) · [Testing](docs/TESTING.md) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

## Support

ArtQR Studio is free to use. If it helps your work, consider starring the repository or [supporting development](docs/support/README.md). Support is entirely optional.

## License

The editor is free to use. Ask the repository owner for permission before redistributing the source.
