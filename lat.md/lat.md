# Wikip research project

Follow an article from a Scholar alert to a proposed encyclopedia edit. Thirteen repositories share this workflow. This handbook tracks the decisions, measurements and integration points that span them.

![Research system from mail and URLs to publication](assets/architecture.png)

## Find your way

Start with the workflow, trace a result back to its experiment or inspect a component at the revision used for this handbook.

- [[status|Current work]] — Recorded findings and outstanding editorial questions.
- [[components|Component guides]] — Locked operating guides and galleries.
- [[architecture|System maps]] — Six views of the whole research system.
- [[repositories|Components]] — Source entry points, checks and galleries for all thirteen tools.
- [[decisions|Decision register]] — Engineering choices, alternatives and triggers for reconsideration.
- [[experiments|Experiment ledger]] — Frozen measurements, limitations and planned comparisons.
- [[benchmarks|Evaluation results]] — What changed with section recovery and shorter reading lists.
- [[editorial|Editorial guide]] — Turn an excerpt into a useful, qualified statement.
- [[models|Inference and retrieval]] — Tune selection, latency and evidence retrieval separately.
- [[operations|Operating guide]] — Set up a workspace and diagnose a failed handoff.
- [[history|Project history]] — What earlier systems taught us and what they no longer describe.
- [[sessions|Agent sessions]] — Audit the entire project and hand verified findings to the implementation session.
- [[roadmap|Five development priorities]] — Review the order, evidence and completion checks.

## Trace an implementation

Select a file or function to read its code here. Use the graph to find other references. A linked comment brings you back to the guide. The source revision at the bottom of each component page opens GitHub.

For example, follow [[research-dashboard/app.py#lifespan|dashboard startup]], [[research-dashboard/static/comparisons.js#clock|the review timer]] or [[research-dashboard/trials.py#report|the comparison results]]. See [[scripts/registry.py#pages|how this handbook is generated]] for the connection between the component directory and the revision lock.

## Where to start

The [[experiments/exp-0029|completed editorial comparison]] covered 20 papers and 72 statements. The reviewer kept 57 unchanged, edited ten and skipped five. The [[experiments/exp-0033|proposed next comparison]] requires fresh papers and separate ratings.

Start with the [[sessions|session briefs]] and [[roadmap|roadmap]]. The [project repository](https://github.com/wikip-co/wikip-research-project) owns the public handbook. The running review desk and private evidence stay separate.
