# Development roadmap

All five development priorities are implemented, verified locally, and pushed to `main`. Live encyclopedia publication remains gated behind explicit operator authorization.

## Current status at a glance

Start with [[how-it-works|How it works end-to-end]] and [[status|Current work]] to see how the completed priorities fit together.

| Priority | Status | Core capability | Governing evidence |
| --- | --- | --- | --- |
| 1. Article composition | **Complete** | Multi-paper drafts, merge/undo, exact diff, delta validation, `git apply --check`, diff-SHA approval | [[decisions/adr-0018]] |
| 2. Paper glossary & context | **Complete** | Deterministic glossary with source spans, ambiguity flags, opt-in desk apply button | [[experiments/exp-0032]] |
| 3. Three-method ranking | **Complete** | 33 unseen papers rated masked; solo-GPU Clef-2 selected (264.9 useful/hr) | [[experiments/exp-0033]], [[decisions/adr-0020]] |
| 4. Destination & taxonomy | **Complete** | Catalog-first matching, confirmed mappings, stale-page detection, optional embeddings benchmarked | [[experiments/exp-0034]], [[decisions/adr-0019]] |
| 5. 12-stage telemetry | **Complete** | Split genuine vs simulated receipts in `#system/workflow` from intake to reader-visible page | [[decisions/adr-0010]], [[decisions/adr-0007]] |

## 1. Complete article composition

Implemented across `research-dashboard`, `research-pipeline`, `markdown-wiki-tools`, and `wiki-research-publisher` under [[decisions/adr-0018|ADR-0018]].

- Loads latest keeps per destination, captures the base content revision, and supports reordering, heading edits, merge/unmerge, and undo while preserving every source digest, quote range, and attribution.
- Reuses duplicate DOI references with exact-token matching, runs publisher delta validation (charging only errors the draft introduces), and proves every mock proposal with `git apply --check`.
- Binds approval to `expected-diff-sha256` and returns HTTP 409 on stale keeps or mutated wiki pages. Mock transport stays simulated until live PR publication is separately authorized.

## 2. Resolve context and abbreviations

Implemented as a deterministic paper-specific glossary in `research-pipeline` with an opt-in editor control in `research-dashboard`.

- Tracks named substances, abbreviations, formulations, experimental models, group codes, comparators, units, and outcomes with exact character offsets back to the archived source.
- Flags conflicting or multi-meaning abbreviations (such as `PANSS`) rather than guessing. Clicking **Apply glossary suggestion** populates the editor without auto-saving and refuses edits exceeding 1,200 characters.
- Preserved `0 / 60` (EXP-0022) and `0 / 57` (EXP-0029) previously unchanged human keeps while recovering `58 / 729` `Limitation` statements in [[experiments/exp-0033|EXP-0033]].

## 3. Compare three ranking methods on unseen papers

Completed under [[experiments/exp-0033|EXP-0033]] on a frozen 60-article unseen manifest (33 completed masked screens, 96 ratings, separate rating store preserving [[experiments/exp-0029|EXP-0029]]).

- Solo-GPU Clef-2 reached **264.9 useful statements per active hour** (78.8% unchanged, 0 quality flags, 4/11 papers source-checked), beating `current` (161.1) and `balanced` (94.8, 3 omission flags).
- [[decisions/adr-0020|ADR-0020]] adopts sequential solo-GPU Clef-2 at three places when available, keeps `current` as the deterministic fallback, and retires `balanced` from default recommendations.

## 4. Improve destination and taxonomy resolution

Implemented with catalog-first matching, editor-confirmed mappings, and stale-destination protection in `markdown-wiki-tools`, `research-pipeline`, and `research-dashboard`.

- Distinguishes constituents, extracts, formulations, and combinations while preserving the exact investigated substance in the evidence record.
- [[experiments/exp-0034|EXP-0034]] benchmarked optional EmbeddingGemma Biomed offline across 24 catalog-derived cases over 248 live pages: 0 wrong auto-routes and 0 chosen-page changes vs catalog-only, so embeddings remain opt-in ([[decisions/adr-0019|ADR-0019]]).

## 5. Measure the full publication workflow

Implemented as a twelve-stage ledger (`workflow_events`) and `#system/workflow` telemetry view in `research-dashboard`.

- Tracks incoming, retrieved, archived, extracted, kept, composed, approved, proposed, pull request, merged, verified deployment, and reader-visible stages independently with idempotent deduplication.
- Separates genuine from simulated receipts so mock tests never inflate live reader-visible counts (which stay at `0` until live PR publication is authorized and verified).

## Next steps for production launch

The codebase is ready for bounded production operation once you enable live publication and schedule your first real batch.

1. Run one bounded production batch with Qwen4 extraction followed by solo-GPU Clef-2 ranking.
2. Compose and approve your first real multi-paper diff in the desk, inspect the mock receipt, then authorize live `wiki-research-publisher` PR creation for that approved diff.
3. Verify the `content` PR lint check passes, merge the PR, confirm `wikip.co` deploys cleanly, and record the real PR, merge, and deployment receipts into telemetry.
4. Keep the authoritative SQLite desk until real production volume justifies migrating to the [[experiments/exp-0021|index recovery]] path.
