# research-dashboard

Private editorial desk for statement review, multi-paper article composition, masked ranking trials, and 12-stage workflow telemetry.

## What it owns

Turns verified `research-pipeline` outputs into versioned private editorial state and validated composition drafts without modifying public wiki pages.

| Area | Modules | Outputs & safety stops |
| --- | --- | --- |
| **Web API & storage** | [[research-dashboard/serve.py]], [[research-dashboard/app.py#lifespan]], [[research-dashboard/store.py]] | Loopback port 8765 (or trusted private LAN), append-only edit history, no public exposure |
| **Statement review** | [[research-dashboard/extracts.py#save]], [[research-dashboard/static/statements.js]], [[research-dashboard/samples.py#register]] | Digest- and version-checked saves, opt-in one-click glossary apply, isolated sample IDs |
| **Placement & taxonomy** | [[research-dashboard/placement.py#resolve]], [[research-dashboard/placement.py#record_mapping]] | Mtime-cached catalog, confirmed `editorial_mappings`, stale-destination warnings |
| **Article composition** | [[research-dashboard/composition.py#preview]], [[research-dashboard/composition.py#merge_draft_items]], [[research-dashboard/composition.py#propose_publication]], [[research-dashboard/static/composition.js#articlePreview]] | Reorder, nested headings, guarded merge/unmerge/undo, publisher delta checks + `git apply --check`, diff-bound approval, mock transport |
| **Jobs & scheduling** | [[research-dashboard/jobs.py#queue_once]], [[research-dashboard/jobs.py#worker]], [[research-dashboard/selection.py#choose]], [[research-dashboard/daily.py#enqueue]] | Lock-free `sync`, cancellable `systemctl start`, partial-batch recovery in `finally:` |
| **Trials & telemetry** | [[research-dashboard/trials.py#schedule]], [[research-dashboard/study.py#prepare]], [[research-dashboard/metrics.py#workflow_report]] | Isolated `pilot`/`replication`/`exp0033` WAL rounds and 12-stage telemetry separating genuine vs simulated receipts |

See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/research-dashboard/tree/a30039dd98b51f67d49d18c3ce8232395c700539/docs/diagrams) for visual maps.

## Operating rule

Verify source digest, offsets, and edit version before appending; keep private decisions and simulated receipts strictly separate from real publications.

- Export only current keeps, and count all positive timed intervals (including repeated edits and skips) in effort metrics.
- Never run two workers against the same `DASH_STATE` SQLite database.

## Verification

Run the offline pytest suite before changing storage, composition validation, placement, job locking, or metrics logic.

- Run `uv run pytest -v` covering [[research-dashboard/tests/test_app.py]], [[research-dashboard/tests/test_composition.py]], and [[research-dashboard/tests/test_metrics.py]].
- Inspect the original quotation and surrounding passage alongside any opt-in glossary suggestion or merged bullet.

## Explore

Follow the desk startup, composition workflow, and trial procedures or inspect the diagrams.

- [[research-dashboard-operation|Start a private review desk]]
- [[research-dashboard-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at a30039dd98](https://github.com/wikip-co/research-dashboard/blob/a30039dd98b51f67d49d18c3ce8232395c700539/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
