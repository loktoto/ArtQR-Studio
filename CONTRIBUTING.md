# Contributing

Open a [bug report or feature request](https://github.com/loktoto/ArtQR-Studio/issues/new/choose). Include the browser, device, reproduction steps and a non-sensitive example. For issues that differ between the hosted and offline editor, include the host URL or the Git revision of the HTML file. See [the security policy](SECURITY.md) for private reports.

1. Create a focused branch from `main`.
2. Run `node --test tests/qr-encoder.test.cjs`. For UI or export changes, run the [browser regression suite](docs/DEVELOPMENT.md#browser-regression-tests) and include the tested revision in the PR.
3. Keep the editor usable as a single offline HTML file. Update all four locale dictionaries for user-facing text changes.
4. Link the related issue and describe the verification in your pull request. Use generated photos and sample payloads in screenshots and exported examples.

Review the [source licensing note](README.md#license) before redistributing the application.
