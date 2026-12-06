# Releasing ArtQR Studio

## Prepare the release

1. Start from the reviewed commit on `main`. Run the [encoder and browser checks](DEVELOPMENT.md#testing) and keep the browser metadata. Note the browser, viewport and export formats verified in the release notes.
2. Scan the final QR exports with real devices using a sample payload. Check the result at the intended print size for SVG or other print exports.
3. Date the changelog entry and select a Git tag for the release. In the commands below, `HEAD` is the commit the tag will point to.

## Package the same revision for both hosts

```sh
revision=$(git rev-parse HEAD)
release_dir=$(mktemp -d)
git archive --format=zip --output="$release_dir/ArtQR-Studio.zip" "$revision" index.html _headers vercel.json
git show "$revision:index.html" > "$release_dir/index.html"
(cd "$release_dir" && shasum -a 256 ArtQR-Studio.zip index.html > SHA256SUMS)
printf '%s\n' "$release_dir"
```

Open the extracted `index.html` with the browser offline. Generate a QR, save a PNG and verify its payload. Attach the archive, standalone HTML and checksums to the GitHub release for the same tag.

## Deploy and verify

1. Record the current deployment on each host. Deploy the reviewed `index.html` with `vercel.json` on Vercel and `_headers` on Cloudflare Pages.
2. From a signed-out client, request both URLs. Compare each HTML response's SHA-256 with the release checksum and confirm the configured security headers are present.
3. Generate a QR from a sample URL on both hosts and confirm PNG, SVG and style JSON downloads. Check WebP on a browser that supports encoding it, and spot-check the mobile layout.
4. Publish the GitHub release once both hosts are verified. If a deployment fails, restore its previous deployment and verify the restored HTML before resuming the release.
