# Testing and limitations

## 2026-12-02 verification
- Original upload imported byte-for-byte; Git blob SHA matched the local original.
- JavaScript syntax checked with Node.
- Independent OpenCV decoding of 16 plain QR matrices: URL, plain text, Wi-Fi and WhatsApp examples, each with L/M/Q/H error correction: 16/16 decoded to the original payload.
- Cloudflare Worker upload succeeded; workers.dev enabled.
- Vercel production deployment reported READY.

## Not yet verified
Browser navigation was blocked by the execution environment, so interactive E2E tests, actual artistic QR decode coverage, visual screenshots, mobile layout, export/clipboard workflows and anonymous HTTP response checks remain unverified. Do not interpret the matrix test as an artistic-export or ISO certification.

## Release checklist
Test all payloads; sample and user photo workflows; both render modes; 14 patterns and seven eye styles; all presets; four languages; theme; JSON round trip; downloads; clipboard; keyboard controls; error handling; mobile overflow; real camera scans of exported graphics; anonymous access to both hosting endpoints. Record browser/version, payload, expected result, actual result and screenshot or decoded result.
