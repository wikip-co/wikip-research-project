# cloudinary-uploader

Resolve approved media inputs and public identifiers before uploading optional assets.

## Operating rule

Separate media delivery from article capture. Review the input list and public identifiers before sending any file. Keep account configuration outside version control.

Start at [src/cloudinary_uploader/client.py#CloudinaryClient](https://github.com/wikip-co/cloudinary-uploader/blob/d265091feee8fada29f18bd9ce86701ce9647158/src/cloudinary_uploader/client.py#L169). See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/cloudinary-uploader/tree/d265091feee8fada29f18bd9ce86701ce9647158/docs/diagrams) for the local flow.

## Verification

Use a test asset and confirm the returned delivery URL. Listing, uploading and deleting are different operations.

Follow [src/cloudinary_uploader/client.py#validate_delivery_url](https://github.com/wikip-co/cloudinary-uploader/blob/d265091feee8fada29f18bd9ce86701ce9647158/src/cloudinary_uploader/client.py#L158) for the corresponding check or workflow.

## Explore

Trace one operation across the commands and the component diagrams.

- [[cloudinary-uploader-operation|Track a media delivery]]
- [[cloudinary-uploader-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at d265091fee](https://github.com/wikip-co/cloudinary-uploader/blob/d265091feee8fada29f18bd9ce86701ce9647158/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
