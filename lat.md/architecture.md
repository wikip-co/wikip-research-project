# System maps

Follow the same article through six views updated on January 1, 2027. The [[repositories|component directory]] links to detailed implementation maps at locked revisions.

## Architecture

A Scholar message or URL enters an eight-stage production conveyor while masked trials feed prompt and ranking updates back through a separate tuning loop.

![Source acquisition through the publication boundary and tuning loop](assets/architecture.png)

## Component dependencies

Look up a tool here when an upstream change affects multiple consumers. `research-dashboard` now imports publisher delta validation directly, and `content` runs the PR lint workflow from `markdown-wiki-tools`.

![Dependencies across the thirteen components](assets/modules.png)

## Command entry points

Operators enter through the web desk, `scholar-alerts`, `research-test`, or `research-autopilot`. Every path converges on the pipeline engine and diff-SHA composition gate before any PR is proposed.

![CLI and dashboard entry points](assets/cli.png)

## Article flow

Four visual zones separate intake safety gates, solo-GPU models plus deterministic helpers, the human editorial control plane, and the isolated tuning loop.

![Article flow across intake gates, solo-GPU models, human desk, and tuning loop](assets/flow.png)

## State machine

The lifecycle tracks all twelve telemetry stages from incoming alert to reader-visible page, including the `Stale` refresh loop when a keep or wiki page changes after approval.

![Twelve-stage article lifecycle](assets/lifecycle.png)

## Editorial statechart

The bounded TLA+ model requires prior approval and a successful final check before publication. TLC reached nine states and twelve steps; the drawing omits three self-loop steps.

![Bounded editorial model](assets/statechart.png)

The [model, configuration, view, diagram sources and verification report](https://github.com/wikip-co/wikip-research-project/tree/main/diagrams) capture this rule. They do not prove runtime safety under concurrent writes, process crashes or changing credentials. See [[decisions/adr-0007|publication boundaries]].

## Persistent records

Each stage keeps its own immutable identity so retries, edits, and mock tests cannot corrupt live metrics or attribution.

The mail store separates message IDs from normalized paper identities (`repair-dois` strips `/full`, `/abstract`, and `.pdf`). Archives bind bytes to SHA-256 digests while preserving newlines. The desk stores versioned keeps, multi-paper composition drafts, diff-SHA approvals, and split genuine-vs-simulated `workflow_events`.
