# research-pipeline diagrams

Follow [[research-pipeline-operation|the operating guide]] alongside these views. The [editable gallery](https://github.com/wikip-co/research-pipeline/tree/22ad6c87ac588c635470fd1c275f939985b30aa8/docs/diagrams) includes the source models and verification notes.

## Architecture

Identify the inputs, local processing and external dependencies.

![research-pipeline Architecture](../assets/research-pipeline-architecture.png)

## Flow and failure paths

Follow a successful operation and its early exits.

![research-pipeline Flow and failure paths](../assets/research-pipeline-flow.png)

## Module dependencies

Locate the code responsible for each handoff.

![research-pipeline Module dependencies](../assets/research-pipeline-modules.png)

## Command entry points

Match the command or control to its implementation.

![research-pipeline Command entry points](../assets/research-pipeline-cli.png)

## State machine

Check when the operation can finish or require intervention.

![research-pipeline State machine](../assets/research-pipeline-lifecycle.png)

## Checked statechart

Inspect the modeled transitions alongside the bounded verification report.

![research-pipeline Checked statechart](../assets/research-pipeline-statechart.png)

## Statement extraction

Trace each suggestion from a verified source to a review packet.

![research-pipeline Statement extraction](../assets/research-pipeline-sections.png)

[Source at 22ad6c87ac](https://github.com/wikip-co/research-pipeline/blob/22ad6c87ac588c635470fd1c275f939985b30aa8/lat.md/diagrams.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
