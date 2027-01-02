# Wikip research project

Follow an article from a Scholar alert to a proposed encyclopedia edit. Thirteen repositories share this workflow. This handbook tracks the decisions, measurements and integration points that span them.

![Research system from mail and URLs to publication](assets/architecture.png)

## Find your way

Start with the plain-English walkthrough, trace a result back to its experiment or inspect a component at the revision used for this handbook.

- [[how-it-works|How it works end-to-end]] — Start here: plain-English 8-stage walkthrough, tuning loop and daily cheat sheet.
- [[status|Current work]] — Production readiness status, completed priorities and remaining authorizations.
- [[components|Component guides]] — Locked operating guides and galleries for all thirteen repositories.
- [[architecture|System maps]] — Six views of the whole research system and twelve-stage lifecycle.
- [[repositories|Components]] — Source entry points, checks and galleries for all thirteen tools.
- [[decisions|Decision register]] — Engineering choices (ADR-0001 through ADR-0020), alternatives and triggers.
- [[experiments|Experiment ledger]] — Frozen measurements (EXP-0001 through EXP-0034) and limitations.
- [[benchmarks|Evaluation results]] — EXP-0033 three-method throughput, limitation recovery and placement results.
- [[editorial|Editorial guide]] — Turn an excerpt into a useful, qualified statement.
- [[models|Inference and retrieval]] — Solo-GPU scheduling, Qwen4 extraction, Clef-2 ranking and optional embeddings.
- [[operations|Operating guide]] — Set up a workspace, check live readiness and diagnose a failed handoff.
- [[history|Project history]] — What earlier systems taught us and what they no longer describe.
- [[sessions|Agent sessions]] — Audit and implementation briefs that established the current baseline.
- [[roadmap|Five development priorities]] — All five priorities implemented locally, with verification criteria.

## Trace an implementation

Select a file or function to read its code here. Use the graph to find other references. A linked comment brings you back to the guide. The source revision at the bottom of each component page opens GitHub.

For example, follow [[research-dashboard/app.py#lifespan|dashboard startup]], [[research-dashboard/static/comparisons.js#clock|the review timer]] or [[research-dashboard/trials.py#report|the comparison results]]. See [[scripts/registry.py#pages|how this handbook is generated]] for the connection between the component directory and the revision lock.

## Where to start

Read [[how-it-works|How it works end-to-end]] first for a fast overview. All five roadmap priorities and all audit blockers are implemented and verified locally, and [[experiments/exp-0033|EXP-0033]] is complete.

In [[experiments/exp-0033|EXP-0033]], solo-GPU Clef-2 reached **264.9 useful statements per active hour** (78.8% unchanged, 0 flags) versus 161.1 for `current` and 94.8 for `balanced`, leading to [[decisions/adr-0020|ADR-0020]]. Live encyclopedia publication stays gated until separately authorized.
