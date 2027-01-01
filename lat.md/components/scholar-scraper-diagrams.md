# scholar-scraper diagrams

Follow [[scholar-scraper-operation|the operating guide]] alongside these views. The [editable gallery](https://github.com/wikip-co/scholar-scraper/tree/73ca3416ee3d94e6b26593ffd76b6b31d3cddf47/docs/diagrams) includes the source models and verification notes.

## Architecture

Identify the inputs, local processing and external dependencies.

![scholar-scraper Architecture](../assets/scholar-scraper-architecture.png)

## Flow and failure paths

Follow a successful operation and its early exits.

![scholar-scraper Flow and failure paths](../assets/scholar-scraper-flow.png)

## Module dependencies

Locate the code responsible for each handoff.

![scholar-scraper Module dependencies](../assets/scholar-scraper-modules.png)

## Command entry points

Match the command or control to its implementation.

![scholar-scraper Command entry points](../assets/scholar-scraper-cli.png)

## State machine

Check when the operation can finish or require intervention.

![scholar-scraper State machine](../assets/scholar-scraper-lifecycle.png)

## Checked statechart

Inspect the modeled transitions alongside the bounded verification report.

![scholar-scraper Checked statechart](../assets/scholar-scraper-statechart.png)

[Source at 73ca3416ee](https://github.com/wikip-co/scholar-scraper/blob/73ca3416ee3d94e6b26593ffd76b6b31d3cddf47/lat.md/diagrams.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
