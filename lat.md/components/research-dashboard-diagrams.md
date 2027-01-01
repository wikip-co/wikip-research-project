# research-dashboard diagrams

Follow [[research-dashboard-operation|the operating guide]] alongside these views. The [editable gallery](https://github.com/wikip-co/research-dashboard/tree/208b3695b3d35d7028183e181395e904e1cb31a9/docs/diagrams) includes the source models and verification notes.

## Architecture

Identify the inputs, local processing and external dependencies.

![research-dashboard Architecture](../assets/research-dashboard-architecture.png)

## Flow and failure paths

Follow a successful operation and its early exits.

![research-dashboard Flow and failure paths](../assets/research-dashboard-flow.png)

## Module dependencies

Locate the code responsible for each handoff.

![research-dashboard Module dependencies](../assets/research-dashboard-modules.png)

## Command entry points

Match the command or control to its implementation.

![research-dashboard Command entry points](../assets/research-dashboard-cli.png)

## State machine

Check when the operation can finish or require intervention.

![research-dashboard State machine](../assets/research-dashboard-lifecycle.png)

## Checked statechart

Inspect the modeled transitions alongside the bounded verification report.

![research-dashboard Checked statechart](../assets/research-dashboard-statechart.png)

## Review and export

Track an edit from a private source to an export.

![research-dashboard Review and export](../assets/research-dashboard-decisions.png)

[Source at 208b3695b3](https://github.com/wikip-co/research-dashboard/blob/208b3695b3d35d7028183e181395e904e1cb31a9/lat.md/diagrams.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
