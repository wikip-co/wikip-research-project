# Current engineering work

Production-ready codebase: all 5 roadmap priorities, audit blockers, live host reconciliation, and EXP-0033 (ADR-0020) are complete; live PR publication awaits explicit first-batch authorization. · 2027-01-01

## Next actions

These priorities reflect recorded evidence. Check the live desk before assuming a review is still pending.

### Reversible multi-paper composition, source-backed glossary, catalog-first taxonomy and simulated telemetry

[[decisions/adr-0018|ADR-0018]] · 1 · Complete — reversible multi-paper composition with publisher delta checks, git apply --check, and diff-SHA approval.

Compose and approve the first real multi-paper diff, then authorize live GitHub PR creation separately.

Owners include research-dashboard, research-pipeline, markdown-wiki-tools, wiki-research-publisher.

### How much of the alternative reading list has an actual rating

[[experiments/exp-0032|EXP-0032]] · 2 · Complete — deterministic paper glossary with opt-in desk apply and 58/729 Limitation statements recovered in EXP-0033.

Use opt-in glossary suggestions during routine statement review while keeping default p-value stripping off.

Owners include research-pipeline, research-dashboard.

### Prefer sequential Clef-2 ranking at three places and retire Balanced from default recommendations

[[decisions/adr-0020|ADR-0020]] · 3 · Complete — EXP-0033 finished (33 unseen papers); solo-GPU Clef-2 reached 264.9 useful/hr (78.8% unchanged, 0 flags).

Run Qwen4 extraction followed by solo-GPU Clef-2 ranking on production batches, with deterministic fallback to current highlights.

Owners include research-pipeline, research-dashboard, local-inference-setup.

### Publisher validation on composition deltas and opt-in glossary application

[[decisions/adr-0019|ADR-0019]] · 4 · Complete — catalog-first destination resolution, confirmed mappings, stale checks, and EXP-0034 offline embedding benchmark.

Keep biomedical embeddings optional until independently labeled human destination cases show measurable improvement.

Owners include markdown-wiki-tools, research-dashboard, research-pipeline.

### Editorial effort

[[decisions/adr-0010|ADR-0010]] · 5 · Complete — 12-stage #system/workflow telemetry separates genuine and simulated receipts; content PR lint and wikip.co link fixes deployed.

Feed real pull request, merge, and Cloudflare deployment receipts into workflow_events once live publication starts.

Owners include research-dashboard, research-pipeline, wiki-research-publisher, content, wikip.co.

### Statement index recovery

[[experiments/exp-0021|EXP-0021]] · offline restore and competing writes verified.

Keep the live SQLite desk authoritative until production volume justifies a reversible index migration.

Owners include research-pipeline.

### Biomedical passage retrieval

[[experiments/exp-0007|EXP-0007]] · passage judgments incomplete.

Complete independent judgments before changing passage-retrieval defaults.

Owners include research-dashboard, research-pipeline.

## Known limits

Review these before interpreting a result.

- Live GitHub PR publication remains intentionally gated behind explicit authorization; genuine reader-visible count stays 0 until the first live PR merges and deploys.
- EXP-0033 completed 11 papers/method (33 total vs 60 target) with a single editor and a full-text imbalance in balanced (7 full / 4 abs); monitor real-world omission and source-check rates during early production batches.
- Exact source matches do not establish paraphrase fidelity; independent fact-checking remains mandatory before approving any Markdown diff.

## Recent decisions and experiments

These records explain the current priorities.

[[decisions/adr-0020|ADR-0020]] · [[experiments/exp-0033|EXP-0033]] · [[decisions/adr-0019|ADR-0019]] · [[experiments/exp-0034|EXP-0034]] · [[decisions/adr-0018|ADR-0018]] · [[decisions/adr-0017|ADR-0017]] · [[experiments/exp-0029|EXP-0029]] · [[experiments/exp-0030|EXP-0030]] · [[experiments/exp-0031|EXP-0031]] · [[experiments/exp-0032|EXP-0032]] · [[experiments/exp-0028|EXP-0028]] · [[decisions/adr-0016|ADR-0016]] · [[experiments/exp-0027|EXP-0027]] · [[decisions/adr-0015|ADR-0015]]
