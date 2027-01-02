# From verified source to an editorial decision

Choose the entry point by side effect: single-paper dry runs, bounded autopilot batches, or private statement intake.

- [[research-pipeline/bin/research-test]] drives one URL, backlog item, or offline replay packet (`--replay`, `--local-only`, `--publish`).
- [[research-pipeline/bin/research-autopilot]] runs a `flock`-locked sequential queue with `RESEARCH_LOCK_HELD=1`, tab-delimited hold tracking (`-F '\t'`), Clef health checks on loopback port 8091, and clean early stops at `MAX_OPEN_PRS` or `MAX_PER_RUN`.
- [[research-pipeline/scripts/bootstrap.sh]] installs the standalone CLIs and environment template without modifying content articles.

## Controller stages and safety stops

[[research-pipeline/lib/controller.py#Job]] connects pre-scrape duplicate checks, archival, classification, drafting, and audit.

1. **Pre-scrape duplicate check:** Calls `markdown-wiki-tools check-ref` on known `RESEARCH_INPUT_DOI` before scraping (`already_cited`).
2. **Retraction & identity verification:** Holds retracted/withdrawn titles permanently (`retraction`), checks Crossref relations, and compares archive checksums with case-insensitive DOI and normalized title matching.
3. **Local drafting & audit:** Uses `LOCAL_LLM_BASE_URL` (default loopback port 8080) with no shell tools, validates findings via [[research-pipeline/lib/findings.py]] and [[research-pipeline/lib/review.py]], and pins zero-based offsets in `evidence.json`.
4. **Publish boundary:** Checks clean `main`, open-PR duplicates, and `--expected-diff-sha256`; read `result.action` and `result.disposition` even on exit 0.

## Troubleshooting and verification

Follow [[research-pipeline/evals/intake.py#capture]] for private intake and [[research-pipeline/evals/section_batch.py#measure]] for statement batches.

- Verify DOI, archive hash, coverage, normalized quote, and character offsets before judging wording.
- Inspect [[research-pipeline/evals/glossary.py#build_glossary]] for source-backed abbreviations/groups and [[research-pipeline/evals/taxonomy.py#resolve_destination]] for destination resolution.
- Re-run validation whenever a quote, source archive, or target page changes; see [[research-pipeline-statements]] for ranking and evaluation rules.

## Run a private comparison

Use [[research-pipeline/evals/exp0033.py]] for unseen 3-method comparisons or [[research-pipeline/evals/paired_statements.py#prepare]] for paired abstract trials.

- **Unseen 3-method harness (EXP-0033):** [[research-pipeline/evals/exp0033.py#collect_prior_exposures]] and [[research-pipeline/evals/exp0033.py#screen_candidates]] exclude every previously seen paper before freezing manifests (`freeze_manifest`), staging masked tasks (`stage_three_method_schedule`), and scoring paper-level cluster bootstrap CIs (`evaluate_results`).
- **Desk replay:** [[research-pipeline/evals/statement_index.py#read_desk]] reads a read-only desk snapshot (supporting `only_kept=True` and per-source error collection) and replays edits twice into an isolated private directory.

## Heading and taxonomy review

Combine [[research-pipeline/evals/taxonomy.py#resolve_destination]] with [[research-pipeline/evals/topic_paths.py#normalize]] to keep pages and nested headings consistent.

- [[research-pipeline/evals/taxonomy.py#resolve_destination]] resolves destinations catalog-first, detects combinations via [[research-pipeline/evals/taxonomy.py#detect_combination]], respects confirmed mappings, and supports an optional EmbeddingGemma similarity hook.
- [[research-pipeline/evals/statement_index.py#heading]] normalizes heading variants on a mirror without altering source records; `--suggest-topics` surfaces up to five nearby heading pairs per subject for human review.

See [[research-pipeline-statements|private statement extraction and evaluation]], [[research-pipeline-diagrams|the system views]], and [[research-pipeline|the component overview]].

[Source at d3cc4fc316](https://github.com/wikip-co/research-pipeline/blob/d3cc4fc3168303a909c1808743d816a9d732ef9d/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
