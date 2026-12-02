# Development and deployment

## Local use
No npm dependencies or build step. Download the repository and open index.html, or serve it locally:

```sh
python3 -m http.server 8080
```
Open http://localhost:8080. The browser handles encoding, photo processing and exports.

## Structure
- index.html: UI, CSS, QR encoder, renderer and localization.
- docs/: multilingual guide, test notes, support details.
- tests/qr-encoder.test.cjs: dependency-free encoder smoke test.
- vercel.json: static hosting security headers.

## Hosting
Vercel production: https://artqr-studio.vercel.app/
Cloudflare Worker mirror: https://artqr-studio.bballinbrowser-loktoto.workers.dev/

Both were deployed from the same index.html snapshot via provider APIs. They are direct deployments, not automatic Git integrations. To update, redeploy the reviewed index.html on both providers. For a future Git-linked setup, connect this repository in the provider dashboard and set framework to Other, build command empty, and output directory to the folder containing index.html. For a new Cloudflare static-assets setup, see https://developers.cloudflare.com/workers/static-assets/.

Do not upload credentials or enable paid services without reviewing costs. No custom domain, environment variables or backend are needed. The current Worker serves HTML directly and is subject to account request limits; a static-assets deployment would be preferable for high traffic.

## Testing
Run node --test tests/qr-encoder.test.cjs. Test final graphics with real scanners and check the four languages and mobile/desktop browsers before releases.
