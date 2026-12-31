# Inference and retrieval

Qwen writes and audits proposals. Decision models can prioritize inputs or check support. Embeddings help locate passages. Each role needs its own quality measure.

## Readiness and scheduling

Record the expected model identity, active profiles and service state before testing. Separate warm and cold starts. Save readiness time, peak memory, physical reads and the number of requests served.

The [[experiments/exp-0005|storage comparison]] measured 178.29 seconds before and 15.20 seconds after changing the storage of the same weights. One three-run cold median was 16.14 seconds. The observation is specific to a constrained host with compressed extents.

For independent title work the [[experiments/exp-0004|concurrency test]] favored Clef alongside Qwen. Overlap also slowed individual audits. Start with sequential checks and use a tested pairing only when batch time matters. Restore the previous state after a controlled trial.

## Decision models

Supply explicit instructions for every question. Keep title and support inputs short. Tune thresholds per task and checkpoint. A missing optional ordering service should leave the original queue available. A required evidence check can stop a draft.

The [[experiments/exp-0003|comparison]] used separate title labels and synthetic support checks. Good title recall cannot validate generated claims. Retain independent checks for subgroup qualifiers, attribution and treatment combinations.

## Finding evidence

BM25 retrieves lexical matches. EmbeddingGemma Biomed can recover related phrasing. Reciprocal rank fusion combines positions across those lists. Feed them verified sections first. Nine known anchors were absent from an earlier evidence pool.

The [[experiments/exp-0007|retrieval test]] measured overlap with previously selected quotes. An independent reader must judge whether a passage actually supports the statement. The Lat CLI uses its own search index for engineering documentation.
