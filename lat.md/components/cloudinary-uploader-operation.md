# Track a media delivery

[[cloudinary-uploader/src/cloudinary_uploader/cli.py]] resolves upload targets and chooses the single or batch path.

Check the intended public identifier, folder, asset type and reuse rights. Use synthetic assets when exercising the upload path.

[[cloudinary-uploader/src/cloudinary_uploader/client.py#CloudinaryClient]] handles remote operations. Keep credential configuration local. Match each returned identifier and delivery URL to its original file before passing a link to a page editor.

## Troubleshooting and verification

Inspect configuration loading in [[cloudinary-uploader/src/cloudinary_uploader/config.py]] when an account cannot be resolved.

Compare the expected resource type and identifier using the read path before retrying a partial batch. Retain the per-file outcomes.

An existing asset may already be referenced elsewhere. Avoid replacing or deleting it during diagnosis. Check the final URL from the intended reader's perspective and verify attribution separately from delivery.

See [[cloudinary-uploader-diagrams|the system views]] and [[cloudinary-uploader|the component overview]].

[Source at 22ea26ee7e](https://github.com/wikip-co/cloudinary-uploader/blob/22ea26ee7e81eb04f85f59c826f8acd1dcc1682a/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
