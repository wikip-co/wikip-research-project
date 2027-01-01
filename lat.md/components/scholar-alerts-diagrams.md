# scholar-alerts diagrams

Follow [[scholar-alerts-operation|the operating guide]] alongside these views. The [editable gallery](https://github.com/wikip-co/scholar-alerts/tree/24c24fb5f4072ded6925d607acd2b112147efa05/docs/diagrams) includes the source models and verification notes.

## Architecture

Identify the inputs, local processing and external dependencies.

![scholar-alerts Architecture](../assets/scholar-alerts-architecture.png)

## Flow and failure paths

Follow a successful operation and its early exits.

![scholar-alerts Flow and failure paths](../assets/scholar-alerts-flow.png)

## Module dependencies

Locate the code responsible for each handoff.

![scholar-alerts Module dependencies](../assets/scholar-alerts-modules.png)

## Command entry points

Match the command or control to its implementation.

![scholar-alerts Command entry points](../assets/scholar-alerts-cli.png)

## State machine

Check when the operation can finish or require intervention.

![scholar-alerts State machine](../assets/scholar-alerts-lifecycle.png)

## Checked statechart

Inspect the modeled transitions alongside the bounded verification report.

![scholar-alerts Checked statechart](../assets/scholar-alerts-statechart.png)

[Source at 24c24fb5f4](https://github.com/wikip-co/scholar-alerts/blob/24c24fb5f4072ded6925d607acd2b112147efa05/lat.md/diagrams.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
