# wiki-research-publisher diagrams

Visual maps of validation, rendering, isolated publication, and PR revision alongside [[wiki-research-publisher-operation|the operating guide]].

The [editable gallery](https://github.com/wikip-co/wiki-research-publisher/tree/3d01c1cbb1861a39fd3c1495e6356379b297abf3/docs/diagrams) includes the editable specs, Mermaid sources, and TLA+ proposal verification report.

## Architecture

Inputs, deterministic validation, exact footnote rendering, isolated Git worktrees, and draft PR or local-only output.

![wiki-research-publisher Architecture](../assets/wiki-research-publisher-architecture.png)

## Flow and failure paths

Validation gates, rendered Markdown checks, duplicate PR stops, and `--local-only` vs draft PR exits.

![wiki-research-publisher Flow and failure paths](../assets/wiki-research-publisher-flow.png)

## Module dependencies

Python package relationships across planning, validation, rendering, Git/PR publishing, revision, and distillation.

![wiki-research-publisher Module dependencies](../assets/wiki-research-publisher-modules.png)

## Command entry points

CLI subcommands (`draft`, `validate-plan`, `publish`, `revise-pr`, `distill-pr`) and their outputs.

![wiki-research-publisher Command entry points](../assets/wiki-research-publisher-cli.png)

## State machine

Lifecycle transitions from planned draft through validation, local commit or PR proposal, and locked-down revision.

![wiki-research-publisher State machine](../assets/wiki-research-publisher-lifecycle.png)

## Checked statechart

Bounded TLA+ model checking when a proposal can open a draft pull request.

![wiki-research-publisher Checked statechart](../assets/wiki-research-publisher-statechart.png)

[Source at 3d01c1cbb1](https://github.com/wikip-co/wiki-research-publisher/blob/3d01c1cbb1861a39fd3c1495e6356379b297abf3/lat.md/diagrams.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
