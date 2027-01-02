# How the system works end-to-end

Read this page first to see how one scholarly paper becomes a live encyclopedia update and how we tune the AI without risking live pages.

![End-to-end system map from intake to live website and tuning loop](assets/architecture.png)

## The 30-second picture

The project has two strictly separate tracks so experiments never leak into live encyclopedia edits.

- **Track A — Production conveyor:** Pulls papers from Gmail or URLs, checks safety gates, extracts quote-backed statements on one GPU at a time, lets you review and compose multi-paper diffs, and opens a guarded pull request only after explicit approval.
- **Track B — Tuning loop:** Runs frozen unseen batches through competing prompts or rankers, hides method names during your masked review, measures useful statements per active hour, and records an experiment plus decision before changing any default.

**Golden rule:** Nothing reaches `wikip.co` automatically. A statement keep, a saved composition draft, an approved Markdown diff, a GitHub pull request, and a live webpage are five separate stages with separate receipts.

## Step-by-step from Gmail to live article

Follow one paper through all eight stations. Each station stops early if a safety gate fails, saving GPU time and your review time.

| Stage | Station | Tool | What happens | Stop-early gate |
| --- | --- | --- | --- | --- |
| 1 | **Mail & URL intake** | `scholar-alerts` | Syncs Google Scholar alerts and normalizes DOIs (stripping `/full`, `/abstract`, `.pdf`). | Duplicate paper keeps your earlier triage. |
| 2 | **Duplicate & wiki check** | `markdown-wiki-tools` | Checks whether the DOI is already cited on `wikip.co` before downloading full text. | Already-covered DOI stops before scraping. |
| 3 | **Safe scrape & archive** | `scholar-scraper` + `source-archiver` | Fetches HTML or PDF with SSRF redirect protection and 25 MB cap, then writes an immutable SHA-256 archive. | Challenge page, wrong title, or hash mismatch holds the paper. |
| 4 | **Study classification** | `study-type-classifier` | Labels both study design (for example `rct`, `meta_analysis`, `in_vivo_animal`) and biological scope (`human`, `animal`, `cell`). | Preserves newlines so References do not fool the classifier. |
| 5 | **Solo-GPU extraction** | `research-pipeline` + `Qwen4-35B` | Extracts quote-anchored statements and explicit `Limitation` statements, plus a deterministic paper glossary and catalog-first destination match. | Unverifiable quotes fail binding; empty papers stay visible. |
| 6 | **Solo-GPU ranking** | `Clef-2` (fallback: `current`) | Stops Qwen4, loads Clef-2 alone on the GPU, and picks the top 3 natural-ingredient findings per paper ([[decisions/adr-0020]]). | Missing Clef-2 falls back cleanly to `current` highlights. |
| 7 | **Human desk & composition** | `research-dashboard` | You Keep/Edit/Skip statements, opt into glossary expansions, combine papers under headings, merge/undo claims, inspect the exact diff, and approve. | Stale edits or changed wiki pages return HTTP 409 and block approval. |
| 8 | **Guarded PR & live site** | `wiki-research-publisher` + `content` + `wikip.co` | Runs delta Markdown checks + `git apply --check`, opens one PR per approved page, runs content PR lint, merges, and deploys Hexo to `wikip.co`. | `expected-diff-sha256` mismatch or lint error blocks publication. |

![Article flow across intake gates, solo-GPU models, human control plane, and tuning loop](assets/flow.png)

## Why the GPU runs one model at a time

Both local models need almost the entire GPU, so running them together slows extraction by 55% and adds memory pressure.

- **Step 1 (Extract):** Start `research-llm` (Qwen4-35B-A3B on loopback) to read verified papers and write quote-anchored statements.
- **Step 2 (Swap):** Stop `research-llm` cleanly to free VRAM.
- **Step 3 (Rank):** Start `clef2-llm` solo on the GPU to score all extracted statements in about 8.7 seconds per paper, then stop it when the batch finishes.

See [[decisions/adr-0011|inference scheduling]] and [[models|inference and retrieval]] for cold-start timings and systemd profiles.

## How we dial in and tune the system

Every tuning change follows the same four-step loop so we only keep changes that measurably save your time without hiding errors.

| Tuning knob | Problem we saw | What we changed | Proof we checked | Current setting |
| --- | --- | --- | --- | --- |
| **Extraction prompt** | `0 / 2,381` `Limitation` statements in [[experiments/exp-0027]]. | Defined `Limitation` explicitly in the prompt and removed leaked fixture phrases. | Recovered `58 / 729` (8.0%) `Limitation` statements in [[experiments/exp-0033]]. | **Active default** |
| **Wording cleanup** | Regex cleanup stripped exact p-values from 4 unchanged human keeps. | Kept aggressive regex stripping off by default; added deterministic paper-specific glossary with one-click opt-in apply in the desk. | `0 / 60` (EXP-0022) and `0 / 57` (EXP-0029) unchanged keeps altered. | **Opt-in in desk** |
| **Top-3 ranking** | `current` surfaced off-target drugs; `balanced` forced low-value slots. | Tested `clef`, `current`, and `balanced` masked on 33 unseen papers in [[experiments/exp-0033]]. | `clef`: **264.9 useful/hr** (78.8% unchanged, 0 flags) vs `current` 161.1 and `balanced` 94.8. | **Solo-GPU Clef-2** ([[decisions/adr-0020]]) |
| **Destination matching** | Ambiguous extracts and formulations risked routing to wrong pages. | Built catalog-first matcher + confirmed editorial mappings + stale-page check; benchmarked EmbeddingGemma Biomed offline ([[experiments/exp-0034]]). | `0` wrong auto-routes; embeddings changed `0` chosen pages at +2.0s / 990 MiB RSS. | **Catalog-first default** ([[decisions/adr-0019]]) |
| **Publisher & PR lint** | 193 of 248 legacy wiki pages have old empty headings; substring DOIs collided. | Exact-token DOI/PMID matching + delta validation (only block errors your draft introduces) + `git apply --check` + PR lint workflow on `content`. | 583 automated tests + isolated resveratrol 2-paper diff & stale-409 verification. | **Active default** ([[decisions/adr-0018]]) |

## What the twelve lifecycle stages track

Telemetry in the dashboard (`#system/workflow`) counts all twelve stages separately and never mixes mock tests with live reader-visible articles.

![Twelve-stage article lifecycle from incoming alert to reader-visible page](assets/lifecycle.png)

1. **Incoming** → 2. **Retrieved** → 3. **Archived** → 4. **Extracted** → 5. **Statement kept** → 6. **Composed draft** → 7. **Approved diff** → 8. **Publication proposal** → 9. **Pull request** → 10. **Merged** → 11. **Verified deployment** → 12. **Reader-visible**.

If a statement or wiki page changes after you approve a diff, the draft moves to **Stale** until you refresh and re-approve.

## Your daily workflow cheat sheet

Once you are ready to run live batches, only four routine actions matter day to day.

1. **Check system health (read-only):** Run `./scripts/status` and `./scripts/doctor` to confirm the desk is up and GPU services are in the expected state.
2. **Pull and extract a small batch:** Sync new alerts with `scholar-alerts`, start `research-llm` for extraction, then run solo-GPU `clef2-llm` ranking for top-3 selection.
3. **Review and compose in the desk:** Open the web dashboard, triage statements (Keep / Edit / Skip, using the optional glossary button when acronyms appear), then open **Composition** to group multi-paper keeps, inspect the exact Markdown diff, and approve.
4. **Publish only when ready:** Start with mock proposals (`simulated: true`) until you authorize live GitHub PR creation; after merge, confirm the `content` PR lint and `wikip.co` Cloudflare Pages deployment succeeded.

## Where to go next

Jump straight to the section you need instead of reading everything in order.

- Want the numbers behind Clef-2 vs Current vs Balanced? Read [[benchmarks|Evaluation results]] and [[experiments/exp-0033|EXP-0033]].
- Want to inspect one specific tool? Open [[repositories|Components]] or [[components|Component guides]].
- Want the exact production readiness checklist? Check [[status|Current work]] and [[operations|Operating guide]].
- Want to see how all 13 repos depend on each other? Open [[architecture|System maps]].
