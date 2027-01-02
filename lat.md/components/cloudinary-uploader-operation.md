# Track a media delivery

Run this optional standalone utility cleanly by separating single-file uploads, batch directory uploads, and read-only checks.

### Inputs and mode selection

[[cloudinary-uploader/src/cloudinary_uploader/cli.py]] loads credentials via [[cloudinary-uploader/src/cloudinary_uploader/config.py]] and routes `upload` into single-file or batch mode.

- **Optional standalone scope:** Used ad-hoc for hosted figures or media; outside the automated research pipeline.
- **Single-file mode (`upload <file>`):** Supports `--folder`, `--public-id`, `--check-exists`, `--overwrite`, `--transform`, and `--validate-url`.
- **Batch/directory mode (`upload <dir>` / multiple paths / `--recursive` / `--ext`):** Expands files with `expand_input_paths` and uploads concurrently (`--concurrency 4`, optional `--fail-fast`).
- **Key restriction:** `--public-id` is invalid in batch/directory mode, and `--check-exists` only queries Cloudinary when both `--check-exists` and `--public-id` are set on a single-file upload.

### Upload, delivery URL, and outputs

[[cloudinary-uploader/src/cloudinary_uploader/client.py#CloudinaryClient]] sends assets, constructs transformed delivery URLs, and returns structured JSON envelopes.

1. Confirm target folder, public identifier, resource type (`auto`, `image`, `video`, `raw`), and reuse rights before uploading.
2. Inspect stdout JSON (`{"ok": true, "result": ...}`) and match each `public_id` and `delivery_url` back to its source file.
3. Pass `--validate-url` ([[cloudinary-uploader/src/cloudinary_uploader/client.py#validate_delivery_url]]) to verify `2xx`/`3xx` HTTP `HEAD` reachability before citing a hosted link.

## Troubleshooting and verification

Check configuration resolution and read-only remote state before retrying a partial batch or modifying an existing asset.

- **Missing credentials:** Inspect [[cloudinary-uploader/src/cloudinary_uploader/config.py]] (`CLOUDINARY_URL` or `CLOUDINARY_CLOUD_NAME` / `CLOUDINARY_API_KEY` / `CLOUDINARY_API_SECRET` via shell, `.env`, or `--env-file`).
- **Partial batch failures:** Retain the per-file JSON `items` report and inspect existing IDs with `exists`, `info`, or `list` before retrying.
- **Safe diagnosis:** Never overwrite or delete a live public ID while troubleshooting; an existing asset may already be linked on a published page.
- See [[cloudinary-uploader-diagrams|the system views]] and [[cloudinary-uploader|the component overview]].

[Source at c246b929e4](https://github.com/wikip-co/cloudinary-uploader/blob/c246b929e43c804bea00e38ef215b2c1df8e303d/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
