# System maps

Follow the same article through six views. The diagrams describe the December 31, 2026 system. The [[repositories|component directory]] links to detailed implementation maps at locked revisions.

## Architecture

A Scholar message or an independent URL begins the process. Capture and verification supply the text. An editor reviews a proposed statement or page change before any publication decision.

![Source acquisition through the publication boundary](assets/architecture.png)

## Component dependencies

Look up a tool here when an upstream change affects multiple consumers. A new normalizer, for example, can change quote offsets in the controller and dashboard even if the archive bytes stay the same.

![Dependencies across the thirteen components](assets/modules.png)

## Command entry points

Operators can enter through the web desk, controller or a standalone tool. The controller coordinates multiple operations. A single-tool check isolates a problem without repeating publication work.

![CLI and dashboard entry points](assets/cli.png)

## Article flow

Identity and evidence checks may stop a record even when retrieval succeeded. Private extraction can still be useful before a page is ready. Reuse verified captures for comparisons.

![Article flow and editorial decisions](assets/flow.png)

## State machine

A held article can reenter review after the source or destination is resolved. Track the article decision independently from individual keeps, an open pull request and a deployed page.

![Article lifecycle](assets/lifecycle.png)

## Editorial statechart

The bounded model requires prior approval and a successful final check. TLC reached nine states and twelve steps. The drawing omits three steps that stay in the same displayed state.

![Bounded editorial model](assets/statechart.png)

The [model, configuration, view, diagram sources and verification report](https://github.com/wikip-co/wikip-research-project/tree/main/diagrams) capture this rule. They do not prove runtime safety under concurrent writes, process crashes or changing credentials. See [[decisions/adr-0007|publication boundaries]].

## Persistent records

The mail store distinguishes message IDs from article records and paper identities. An archive stores bytes and a receipt. A normalized packet supplies offsets for a particular text. The desk stores versions of choices against that packet.

A publisher consumes a page plan. A pull request records a proposed content change. Site delivery has its own result. The proposed [[experiments/exp-0013|statement index]] must retain those separate identities, including when one passage informs more than one subject.
