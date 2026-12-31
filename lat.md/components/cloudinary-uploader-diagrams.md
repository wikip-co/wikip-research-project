# cloudinary-uploader diagrams

Follow [[cloudinary-uploader-operation|the operating guide]] alongside these views. The [editable gallery](https://github.com/wikip-co/cloudinary-uploader/tree/d265091feee8fada29f18bd9ce86701ce9647158/docs/diagrams) includes the source models and verification notes.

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

[Source at d265091fee](https://github.com/wikip-co/cloudinary-uploader/blob/d265091feee8fada29f18bd9ce86701ce9647158/lat.md/diagrams.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
