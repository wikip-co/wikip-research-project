# wiki-research-publisher diagrams

Follow [[wiki-research-publisher-operation|the operating guide]] alongside these views. The [editable gallery](https://github.com/wikip-co/wiki-research-publisher/tree/bedf68d74dd2491c7201ac9652d468c89eb1eb6b/docs/diagrams) includes the source models and verification notes.

## Architecture

Identify the inputs, local processing and external dependencies.

![wiki-research-publisher Architecture](../assets/wiki-research-publisher-architecture.png)

## Flow and failure paths

Follow a successful operation and its early exits.

![wiki-research-publisher Flow and failure paths](../assets/wiki-research-publisher-flow.png)

## Module dependencies

Locate the code responsible for each handoff.

![wiki-research-publisher Module dependencies](../assets/wiki-research-publisher-modules.png)

## Command entry points

Match the command or control to its implementation.

![wiki-research-publisher Command entry points](../assets/wiki-research-publisher-cli.png)

## State machine

Check when the operation can finish or require intervention.

![wiki-research-publisher State machine](../assets/wiki-research-publisher-lifecycle.png)

## Checked statechart

Inspect the modeled transitions alongside the bounded verification report.

![wiki-research-publisher Checked statechart](../assets/wiki-research-publisher-statechart.png)

[Source at bedf68d74d](https://github.com/wikip-co/wiki-research-publisher/blob/bedf68d74dd2491c7201ac9652d468c89eb1eb6b/lat.md/diagrams.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
