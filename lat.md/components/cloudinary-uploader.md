# cloudinary-uploader

Resolve approved media inputs and public identifiers before uploading optional assets.

## Operating rule

Separate media delivery from article capture. Review the input list and public identifiers before sending any file. Keep account configuration outside version control.

Start at [[cloudinary-uploader/src/cloudinary_uploader/client.py#CloudinaryClient]]. See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/cloudinary-uploader/tree/6f5422fd4885e79177d09dba9642feb6bf572d89/docs/diagrams) for the local flow.

## Verification

Use a test asset and confirm the returned delivery URL. Listing, uploading and deleting are different operations.

Follow [[cloudinary-uploader/src/cloudinary_uploader/client.py#validate_delivery_url]] for the corresponding check or workflow.

## Explore

Trace one operation across the commands and the component diagrams.

- [[cloudinary-uploader-operation|Track a media delivery]]
- [[cloudinary-uploader-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at 6f5422fd48](https://github.com/wikip-co/cloudinary-uploader/blob/6f5422fd4885e79177d09dba9642feb6bf572d89/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
