# cloudinary-uploader diagrams

Follow [[cloudinary-uploader-operation|the operating guide]] alongside these views. The [editable gallery](https://github.com/wikip-co/cloudinary-uploader/tree/22ea26ee7e81eb04f85f59c826f8acd1dcc1682a/docs/diagrams) includes the source models and verification notes.

## Architecture

Identify the inputs, local processing and external dependencies.

![cloudinary-uploader Architecture](../assets/cloudinary-uploader-architecture.png)

## Flow and failure paths

Follow a successful operation and its early exits.

![cloudinary-uploader Flow and failure paths](../assets/cloudinary-uploader-flow.png)

## Module dependencies

Locate the code responsible for each handoff.

![cloudinary-uploader Module dependencies](../assets/cloudinary-uploader-modules.png)

## Command entry points

Match the command or control to its implementation.

![cloudinary-uploader Command entry points](../assets/cloudinary-uploader-cli.png)

## State machine

Check when the operation can finish or require intervention.

![cloudinary-uploader State machine](../assets/cloudinary-uploader-lifecycle.png)

## Checked statechart

Inspect the modeled transitions alongside the bounded verification report.

![cloudinary-uploader Checked statechart](../assets/cloudinary-uploader-statechart.png)

[Source at 22ea26ee7e](https://github.com/wikip-co/cloudinary-uploader/blob/22ea26ee7e81eb04f85f59c826f8acd1dcc1682a/lat.md/diagrams.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
