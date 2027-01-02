# research-pipeline diagrams

Visual maps of both the controller/autopilot path and the private statement, glossary, taxonomy, and evaluation modules alongside [[research-pipeline-operation|the operating guide]].

The [editable gallery](https://github.com/wikip-co/research-pipeline/tree/d3cc4fc3168303a909c1808743d816a9d732ef9d/docs/diagrams) includes the editable specs, Mermaid sources, and TLA+ draft-path verification report.

## Architecture

End-to-end inputs, pre-scrape duplicate guard, archival, controller drafting, and private statement/glossary/taxonomy paths.

![research-pipeline Architecture](../assets/research-pipeline-architecture.png)

## Flow and failure paths

Pre-scrape `check-ref`, retraction and identity holds, drafting, quote verification, and publish vs hold exits.

![research-pipeline Flow and failure paths](../assets/research-pipeline-flow.png)

## Module dependencies

Code dependencies across `lib/` controller modules and `evals/` extraction, glossary, taxonomy, shortlist, and evaluation modules.

![research-pipeline Module dependencies](../assets/research-pipeline-modules.png)

## Command entry points

Shell launchers (`research-test`, `research-autopilot`) and Python evaluation/intake scripts with their outputs.

![research-pipeline Command entry points](../assets/research-pipeline-cli.png)

## State machine

Lifecycle of an article from intake and pre-scrape check through archival, verification, hold, or draft proposal.

![research-pipeline State machine](../assets/research-pipeline-lifecycle.png)

## Checked statechart

Bounded TLA+ model checking when a verified source can produce a reviewable candidate.

![research-pipeline Checked statechart](../assets/research-pipeline-statechart.png)

## Statement extraction

Trace each private statement from verified archive sections to a ranked review packet.

![research-pipeline Statement extraction](../assets/research-pipeline-sections.png)

[Source at d3cc4fc316](https://github.com/wikip-co/research-pipeline/blob/d3cc4fc3168303a909c1808743d816a9d732ef9d/lat.md/diagrams.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
