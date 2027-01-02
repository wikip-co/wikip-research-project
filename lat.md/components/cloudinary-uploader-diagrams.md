# cloudinary-uploader diagrams

Visual architecture, CLI surface, single-vs-batch upload flow, and lifecycle for the optional standalone media utility.

Follow [[cloudinary-uploader-operation|the operating guide]] alongside these views. The [editable gallery](https://github.com/wikip-co/cloudinary-uploader/tree/c246b929e43c804bea00e38ef215b2c1df8e303d/docs/diagrams) includes the source models and verification notes.

## Architecture

Optional standalone local-to-Cloudinary workflow separating credential config, path expansion, uploads, and read/admin APIs.

![cloudinary-uploader Architecture](../assets/cloudinary-uploader-architecture.png)

## Flow and failure paths

Single-file (`--public-id` + optional `--check-exists`) vs. batch directory upload path and explicit error exits.

![cloudinary-uploader Flow and failure paths](../assets/cloudinary-uploader-flow.png)

## Module dependencies

CLI entrypoint, `CloudinaryClient`, config loader, models, and typed errors mapped to each handoff.

![cloudinary-uploader Module dependencies](../assets/cloudinary-uploader-modules.png)

## Command entry points

`upload` (single-file and batch), `exists`/`info`/`list`, `download`, and `delete` subcommands mapped to outputs.

![cloudinary-uploader Command entry points](../assets/cloudinary-uploader-cli.png)

## State machine

Asset upload lifecycle from path expansion through API transfer, delivery URL construction, and batch error capture.

![cloudinary-uploader State machine](../assets/cloudinary-uploader-lifecycle.png)

## Checked statechart

Bounded TLA+ verification of the upload path and explicit failure exits.

![cloudinary-uploader Checked statechart](../assets/cloudinary-uploader-statechart.png)

[Source at c246b929e4](https://github.com/wikip-co/cloudinary-uploader/blob/c246b929e43c804bea00e38ef215b2c1df8e303d/lat.md/diagrams.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
