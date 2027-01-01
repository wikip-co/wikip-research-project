# source-archiver diagrams

Follow [[source-archiver-operation|the operating guide]] alongside these views. The [editable gallery](https://github.com/wikip-co/source-archiver/tree/749b567d2bce677f1c97b4d4fce659e614047ba9/docs/diagrams) includes the source models and verification notes.

## Architecture

Identify the inputs, local processing and external dependencies.

![source-archiver Architecture](../assets/source-archiver-architecture.png)

## Flow and failure paths

Follow a successful operation and its early exits.

![source-archiver Flow and failure paths](../assets/source-archiver-flow.png)

## Module dependencies

Locate the code responsible for each handoff.

![source-archiver Module dependencies](../assets/source-archiver-modules.png)

## Command entry points

Match the command or control to its implementation.

![source-archiver Command entry points](../assets/source-archiver-cli.png)

## State machine

Check when the operation can finish or require intervention.

![source-archiver State machine](../assets/source-archiver-lifecycle.png)

## Checked statechart

Inspect the modeled transitions alongside the bounded verification report.

![source-archiver Checked statechart](../assets/source-archiver-statechart.png)

[Source at 749b567d2b](https://github.com/wikip-co/source-archiver/blob/749b567d2bce677f1c97b4d4fce659e614047ba9/lat.md/diagrams.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
