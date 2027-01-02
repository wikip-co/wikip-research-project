# cloudinary-uploader

Optional standalone CLI and Python client for hosting, inspecting, downloading, and deleting Cloudinary media assets outside the automated research pipeline.

## Operating rule

Treat media hosting as a separate, optional manual step from article capture and drafting. Keep credentials outside version control and review inputs before uploading.

- **Scope:** Standalone utility — not required or invoked by automated research intake, drafting, or publishing.
- **Entry point:** Start at [[cloudinary-uploader/src/cloudinary_uploader/client.py#CloudinaryClient]] (or CLI wrapper [[cloudinary-uploader/src/cloudinary_uploader/cli.py]]) with credentials loaded via [[cloudinary-uploader/src/cloudinary_uploader/config.py]].
- **Safety stops:**
  - `--check-exists` applies **only to single-file uploads with `--public-id`** (batch/directory uploads reject `--public-id` and do not pre-check existence).
  - `overwrite` defaults to `False`; use read-only `exists` / `info` / `list` before modifying remote assets.
  - Downloads write atomically via a same-directory temp file with sanitized filenames.
- **References:** See the [system handbook](https://wikip-co.github.io/wikip-research-project/) and [component diagrams](https://github.com/wikip-co/cloudinary-uploader/tree/c246b929e43c804bea00e38ef215b2c1df8e303d/docs/diagrams).

## Verification

Exercise uploads with a synthetic test asset and verify the returned delivery URL before sharing links.

- Confirm HTTP reachability with `--validate-url` ([[cloudinary-uploader/src/cloudinary_uploader/client.py#validate_delivery_url]]).
- Keep read operations (`exists`, `info`, `list`) separate from mutating operations (`upload`, `delete`).

## Explore

Trace single-file vs. batch uploads, credential loading, and delivery verification across the guide and diagrams.

- [[cloudinary-uploader-operation|Track a media delivery]]
- [[cloudinary-uploader-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at c246b929e4](https://github.com/wikip-co/cloudinary-uploader/blob/c246b929e43c804bea00e38ef215b2c1df8e303d/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
