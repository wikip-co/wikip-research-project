# source-archiver diagrams

Follow [[source-archiver-operation|the operating guide]] alongside these views. The [editable gallery](https://github.com/wikip-co/source-archiver/tree/ea445996a095d0f774606f7b0dfa519a7c05d86f/docs/diagrams) includes the source models and verification notes.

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

[Source at ea445996a0](https://github.com/wikip-co/source-archiver/blob/ea445996a095d0f774606f7b0dfa519a7c05d86f/lat.md/diagrams.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
