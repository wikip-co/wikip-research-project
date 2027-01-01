# Current engineering work

P0/P1 audit blockers resolved and Priorities 1-5 implemented locally; awaiting EXP-0033 human review and live host reconciliation · 2027-01-01

## Next actions

These priorities reflect recorded evidence. Check the live desk before assuming a review is still pending.

### Reversible multi-paper composition, source-backed glossary, catalog-first taxonomy and simulated telemetry

[[decisions/adr-0018|ADR-0018]] · 1 · Reversible composition, exact diff and mock proposal verified.

Exercise interactive composition on additional multi-paper destinations and authorize real publication transport separately when ready.

Owners include research-dashboard, research-pipeline, markdown-wiki-tools, wiki-research-publisher.

### How much of the alternative reading list has an actual rating

[[experiments/exp-0032|EXP-0032]] · 2 · Source-backed paper glossary implemented and evaluated.

Review surfaced glossary suggestions in the statement desk; keep default p-value stripping off so EXP-0025 unchanged keeps remain 0 modified.

Owners include research-pipeline, research-dashboard.

### Three-place ranking on previously unseen articles

[[experiments/exp-0033|EXP-0033]] · 3 · Three-method runner built and 60 unseen articles frozen privately.

Run intake and staging on the frozen private manifest when GPU services are started, then collect independent human ratings at /comparisons?round=exp0033.

Owners include research-pipeline, research-dashboard.

### Separate the page subject from its heading path

[[decisions/adr-0016|ADR-0016]] · 4 · Catalog-first taxonomy and confirmed mappings implemented.

Catalog-only matching reached 94.7% top-1 on the local placement benchmark with 0 wrong auto-matches; keep biomedical embeddings optional.

Owners include markdown-wiki-tools, research-dashboard, research-pipeline.

### Editorial effort

[[decisions/adr-0010|ADR-0010]] · 5 · Twelve-stage workflow metrics and synthetic receipt reconciliation verified.

Feed real pull request, merge and deployment receipts into workflow_events once live publication is separately authorized.

Owners include research-dashboard, research-pipeline, wiki-research-publisher, content, wikip.co.

### Statement index recovery

[[experiments/exp-0021|EXP-0021]] · offline restore and competing writes verified.

Keep the live desk authoritative. Plan reversible cutover only if production scale warrants it.

Owners include research-pipeline.

### Biomedical passage retrieval

[[experiments/exp-0007|EXP-0007]] · passage judgments incomplete.

Complete independent judgments before changing retrieval defaults.

Owners include research-dashboard, research-pipeline.

## Known limits

Review these before interpreting a result.

- Live host systemd units still carry legacy 98-qwen4-dd6b0fa.conf (--host 0.0.0.0); run local-inference-setup/scripts/install-systemd.sh --profile qwen4-35b-a3b --reconcile after confirming loopback-only binding.
- Live alerts.db still contains historical /full and /abstract DOI suffixes and raw_metadata_json body payloads; back up and run scholar-alerts repair-dois before vacuuming.
- EXP-0033 human ratings remain pending until the frozen 60-paper manifest is extracted and reviewed.
- Exact source matches do not establish paraphrase fidelity; independent fact-checking remains necessary.

## Recent decisions and experiments

These records explain the current priorities.

[[decisions/adr-0018|ADR-0018]] · [[experiments/exp-0033|EXP-0033]] · [[decisions/adr-0017|ADR-0017]] · [[experiments/exp-0029|EXP-0029]] · [[experiments/exp-0030|EXP-0030]] · [[experiments/exp-0031|EXP-0031]] · [[experiments/exp-0032|EXP-0032]] · [[experiments/exp-0028|EXP-0028]] · [[decisions/adr-0016|ADR-0016]] · [[experiments/exp-0027|EXP-0027]] · [[decisions/adr-0015|ADR-0015]]
