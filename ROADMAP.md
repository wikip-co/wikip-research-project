# Engineering roadmap

All five priorities are implemented, tested, and documented. Start with [How the system works end-to-end](lat.md/how-it-works.md), [current work](lat.md/status.md) and [the session handoff](HANDOFF.md).

The [full roadmap](lat.md/roadmap.md) records the evidence, completion checks, and production launch steps for each priority.

1. **Complete** — Multi-paper composition with reversible edits, publisher delta validation, `git apply --check`, exact Markdown diff, and diff-SHA approval ([ADR-0018](records/ADR-0018.json)).
2. **Complete** — Paper-specific deterministic glossary with verified source spans, ambiguity flags, opt-in desk apply, and recovered `Limitation` extraction ([EXP-0032](records/EXP-0032.json), [EXP-0033](records/EXP-0033.json)).
3. **Complete** — Three-method masked ranking comparison on unseen articles completed; solo-GPU Clef-2 selected with deterministic `current` fallback ([EXP-0033](records/EXP-0033.json), [ADR-0020](records/ADR-0020.json)).
4. **Complete** — Catalog-first destination and taxonomy matching with confirmed editorial mappings, stale-page detection, and optional biomedical embeddings benchmarked offline ([EXP-0034](records/EXP-0034.json), [ADR-0019](records/ADR-0019.json)).
5. **Complete** — Twelve-stage workflow telemetry separating genuine and simulated receipts from intake through verified deployment ([ADR-0010](records/ADR-0010.json)).

Use the [decision register](lat.md/decisions/decisions.md) and [experiment ledger](lat.md/experiments/experiments.md) to inspect the evidence behind each decision.
