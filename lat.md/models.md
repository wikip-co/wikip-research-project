# Inference and retrieval

Qwen4 writes and audits quote-anchored proposals. Clef-2 ranks top-3 statements solo on the GPU after Qwen4 stops. Embeddings stay optional for passage and destination lookup.

## Readiness and solo-GPU scheduling

Both local LLM services bind strictly to loopback via reconciled systemd units and run sequentially rather than concurrently to avoid VRAM and throughput contention.

- **Extraction (`research-llm`):** Qwen4-35B-A3B extracts statements and `Limitation` candidates (1,114.17 seconds across 60 screened papers in [[experiments/exp-0033|EXP-0033]]).
- **Ranking (`clef2-llm`):** Stop `research-llm`, start `clef2-llm` solo on the GPU, score all extracted statements (~8.7 seconds per paper, 296.72 seconds across 696 unique quotes in [[experiments/exp-0033|EXP-0033]]), then stop it.
- **Fallback:** If `clef2-llm` is unavailable, [[decisions/adr-0020|ADR-0020]] falls back deterministically to `current` highlights without blocking extraction.

The [[experiments/exp-0005|storage comparison]] measured 178.29 seconds before and 15.20 seconds after changing weight storage (three-run cold median 16.14 seconds). Record the expected model identity, active profile, and service state before any benchmark. See [[decisions/adr-0011|inference scheduling]].

## Decision models

Supply explicit instructions for every question, keep inputs short, and tune thresholds per task. A missing optional ranking service leaves the original queue intact; a required evidence check can stop a draft.

In [[experiments/exp-0033|EXP-0033]], Clef-2's natural-ingredient filter cut skipped statements from 13 (`current`) and 17 (`balanced`) down to 6 while lifting throughput to 264.9 useful statements per active hour. Independent editorial checks remain mandatory for subgroup qualifiers, attribution, and combination interventions.

## Finding evidence and destinations

Lexical matching handles routine lookups at near-zero cost; optional biomedical embeddings run only when explicitly requested and justified by measured gain.

- **Destination placement:** Catalog-first matching plus confirmed editorial mappings scored 1.00 top-1 and 0 wrong auto-routes in [[experiments/exp-0034|EXP-0034]]. Adding CPU EmbeddingGemma Biomed changed 0 chosen pages while adding 2.004 seconds of scoring (+2.536 seconds load) and 989.5 MiB peak RSS, so embeddings stay opt-in ([[decisions/adr-0019|ADR-0019]]).
- **Passage retrieval:** BM25 plus optional EmbeddingGemma Biomed with reciprocal rank fusion recovers related phrasing after verified section parsing ([[experiments/exp-0007|EXP-0007]]). The Lat CLI maintains its own separate search index for engineering documentation.
