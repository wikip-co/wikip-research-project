# research-pipeline

Orchestrate single-paper verification and publishing, plus private statement extraction, glossary building, taxonomy resolution, and blind evaluations.

## What it owns

Coordinates the standalone `wikip-co` CLIs along two separate paths: bounded article drafting and private statement review.

| Path | Key modules | Outputs & safety stops |
| --- | --- | --- |
| **Controller & Autopilot** | [[research-pipeline/lib/controller.py#Job]], [[research-pipeline/bin/research-test]], [[research-pipeline/bin/research-autopilot]] | Pre-scrape `check-ref`, permanent `retraction` holds, diff SHA-256 pinning, `flock`, clean `MAX_OPEN_PRS` stops |
| **Private Statements** | [[research-pipeline/evals/statements.py#build]], [[research-pipeline/evals/section_batch.py#measure]], [[research-pipeline/evals/shortlists.py#choose]] | Section-budgeted claims (with `Limitation`), non-lossy dedup, `clef` 3-slot shortlist / `current` fallback |
| **Glossary & Taxonomy** | [[research-pipeline/evals/glossary.py#build_glossary]], [[research-pipeline/evals/taxonomy.py#resolve_destination]], [[research-pipeline/evals/topic_paths.py#normalize]] | Source-backed abbreviations/models/groups and catalog-first destination resolution |
| **Evaluation & Replay** | [[research-pipeline/evals/exp0033.py#evaluate_results]], [[research-pipeline/evals/statement_index.py#read_desk]], [[research-pipeline/evals/reading_checks.py#recover]] | Prior-exposure screening, paper-level cluster bootstrap CIs, isolated desk replay |

See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/research-pipeline/tree/d3cc4fc3168303a909c1808743d816a9d732ef9d/docs/diagrams) for visual flows.

## Operating rule

Bind every claim to a verified archive hash and zero-based offsets in normalized text; keep private artifacts outside Git.

- Rank highlights separately from collecting statements so null results, limitations, and experimental models remain inspectable.
- Never silently substitute a different paper on DOI or title mismatch.

## Verification

Run the offline pytest suite before changing controller, extraction, glossary, taxonomy, or evaluation logic.

- Run `uv run pytest -v` covering [[research-pipeline/tests/test_controller.py]], [[research-pipeline/tests/test_statements.py]], [[research-pipeline/tests/test_shortlists.py]], [[research-pipeline/tests/test_glossary.py]], [[research-pipeline/tests/test_taxonomy.py]], and [[research-pipeline/tests/test_exp0033.py]].
- Compare the same archived packet before and after parser changes; quote matching never proves paraphrase accuracy.

## Source sections

Read the private statement guide for shortlist rankings, glossary context, and evaluation harnesses.

- [[research-pipeline-statements]] — Statement extraction, shortlists, glossary, taxonomy, and EXP-0033 evaluation.

## Explore

Trace one paper through the controller or view the architecture and module diagrams.

- [[research-pipeline-operation|From verified source to an editorial decision]]
- [[research-pipeline-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at d3cc4fc316](https://github.com/wikip-co/research-pipeline/blob/d3cc4fc3168303a909c1808743d816a9d732ef9d/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
