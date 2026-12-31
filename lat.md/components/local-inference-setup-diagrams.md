# local-inference-setup diagrams

Follow [[local-inference-setup-operation|the operating guide]] alongside these views. The [editable gallery](https://github.com/wikip-co/local-inference-setup/tree/21c27dc837961eda7db8297f6d92f6f9746f83af/docs/diagrams) includes the source models and verification notes.

## Architecture

Identify the inputs, local processing and external dependencies.

![local-inference-setup Architecture](../assets/local-inference-setup-architecture.png)

## Flow and failure paths

Follow a successful operation and its early exits.

![local-inference-setup Flow and failure paths](../assets/local-inference-setup-flow.png)

## Module dependencies

Locate the code responsible for each handoff.

![local-inference-setup Module dependencies](../assets/local-inference-setup-modules.png)

## Command entry points

Match the command or control to its implementation.

![local-inference-setup Command entry points](../assets/local-inference-setup-cli.png)

## State machine

Check when the operation can finish or require intervention.

![local-inference-setup State machine](../assets/local-inference-setup-lifecycle.png)

## Checked statechart

Inspect the modeled transitions alongside the bounded verification report.

![local-inference-setup Checked statechart](../assets/local-inference-setup-statechart.png)

[Source at 21c27dc837](https://github.com/wikip-co/local-inference-setup/blob/21c27dc837961eda7db8297f6d92f6f9746f83af/lat.md/diagrams.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
