# Testing and limitations

## 2026-12-02 verification (release commit aa0027f)
- Original upload imported byte-for-byte; Git blob SHA matched the local original.
- JavaScript syntax checked with Node.
- Independent OpenCV decoding: 16 plain QR matrices (URL, text, Wi-Fi and WhatsApp × L/M/Q/H), 16/16 matched.
- Local Chromium: original default artistic QR failed independent decode. Revised high-contrast botanical photo default and clean classic sample both decoded to https://example.com.
- Local Chromium: all 8 payload categories rendered without error; 14 patterns and 7 finder eyes rendered; 4 language selections worked; theme switched; PNG, SVG, WebP downloads were triggered; 390px viewport had no horizontal overflow; zero uncaught page errors in this run.
- Local browser tests loaded the source into an isolated document with a storage stub because environment navigation to file and localhost was blocked. They do not verify browser persistence or hosted network behavior.
- Cloudflare Worker upload succeeded; workers.dev enabled. Vercel production was deployed from the same release source.

## Repeatable design-to-scan sample

Use a synthetic payload such as `https://example.com`; do not use actual Wi-Fi or contact details. Test **Clean Artistic QR** first using its high-contrast default, then use the bundled **Photo Fusion** sample. Keep the exported quiet zone intact.

| Export | Check before calling it a pass |
| --- | --- |
| PNG | Decode the saved file and compare the resulting text to the exact payload. |
| SVG | Open the saved vector, render or print at the intended size, then scan that output. |
| WebP | Decode the saved WebP (or scan the rendered file) and compare the exact payload. |

Record the source/deployment revision, browser, preset, format and scanner. The historical 16/16 result above covers matrix decoding only. The historical download checks do not prove that every exported format decoded. Label an unsupported format or untested scanner separately.

## Remaining checks
No guarantee that all artistic combinations decode. Test actual exported graphics with several scanner apps. Safari/Firefox, actual mobile devices, image upload/drop/paste, clipboard, JSON round trip, persistent storage, all buttons and cross-browser accessibility still require full validation. Independent anonymous HTTP testing for both hosts was unavailable in this environment. The scan-health score is a heuristic, not certification.

## Release checklist
Test all payloads; sample and user photo workflows; both render modes; 14 patterns and seven eye styles; all presets; four languages; theme; JSON round trip; downloads; clipboard; keyboard controls; error handling; mobile overflow; real camera scans of exported graphics; anonymous access to both hosting endpoints. Record browser/version, payload, expected result, actual result and screenshot or decoded result.
