# Reading the benchmarks

The unit of measurement changed from a page draft to a statement and now to verified multi-paper contributions. Compare like units and keep the original first outcome when a later check recovers an article.

## EXP-0033 three-method ranking comparison

One editor completed 33 masked screens across 96 statements on unseen articles in 1,354.78 active seconds. Solo-GPU Clef-2 delivered the highest throughput and fewest skips with zero quality flags.

![EXP-0033 statements per active editorial hour by ranking method](assets/exp0033.png)

![EXP-0033 editorial ratings across 96 statements](assets/exp0033-outcomes.png)

| Method | Papers (abs / full) | Unchanged | Edited usable | Skipped | Flags | Active sec | Source check sec (papers) | Useful / active hr |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Clef-2 (solo-GPU)** | 11 (7 / 4) | 26 | 1 | 6 | 0 | 366.98 | 62.21 (4) | **264.9** |
| **Current highlights** | 11 (7 / 4) | 15 | 2 | 13 | 0 | 379.90 | 0.00 (0) | **161.1** |
| **Balanced (3-slot)** | 11 (4 / 7) | 15 | 1 | 17 | 3 | 607.90 | 255.93 (5) | **94.8** |

Intake screened 60 unseen papers, producing 34 suggestions, 19 empty extractions, 4 identity holds, and 3 unavailable abstracts. Prompt fixes recovered **58 `Limitation` statements out of 729 (8.0%)**, up from `0 / 2,381` in [[experiments/exp-0027|EXP-0027]].

Read [[experiments/exp-0033|EXP-0033]] for confidence intervals and caveats (11 papers/method vs 20 target, full-text mix in `balanced`, single reviewer) and [[decisions/adr-0020|ADR-0020]] for the production ranking decision.

## EXP-0034 destination placement benchmark

Offline catalog-first resolution matched catalog plus EmbeddingGemma Biomed on every decision across 24 catalog-derived cases over 248 live wiki pages.

| Matcher | Top-1 | Top-3 | Wrong auto-routes | Unresolved | Chosen-page changes | Scoring time | Peak RSS |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Catalog-only** | 1.00 | 1.00 | 0 | 11 | — | 0.004 s | baseline |
| **Catalog + EmbeddingGemma Biomed** | 1.00 | 1.00 | 0 | 11 | 0 | 2.004 s (+2.536 s load) | 989.5 MiB |

Embeddings remain optional behind a flag per [[decisions/adr-0019|ADR-0019]] until independently labeled human destination cases demonstrate measurable gain.

## Drafts and holds

A candidate is a page edit awaiting review. A hold records the first unresolved check. One paper can fail several checks. Changing the first check can move a record into a different category without producing a draft.

| First stop | What to inspect |
| --- | --- |
| Identity or partial source | Verify title, identifier and the actual captured article. Try another source when warranted. |
| Scope or intervention | Find a qualifying natural item, its formulation and the tested exposure. |
| Evidence or support | Compare the proposed interpretation with its passage, including nearby qualifiers. |
| Null direction or duplicate outcome | Check the overall effect, subgroup direction and endpoint identity. |
| Target or validation | Confirm the destination, citation syntax and proposed diff. |
| Empty extraction | Inspect headings, sentence selection and rejected bindings after source verification. |

The [[experiments/exp-0001|54-alert trial]] and [[experiments/exp-0015|100-alert draft trial]] each yielded one candidate unchanged after AI screening. In the [[experiments/exp-0016|matched controller comparison]], scope and validation holds fell from 71 to 55 while primary candidates fell from 16 to 13. Counting fewer holds alone would have suggested an improvement.

## Section recovery

Flattened publisher headings caused portions of full papers to be read as abstracts. Rechecking the same 39 papers recovered material in introductions and discussions.

Inspect [[scripts/aggregate.py#summarize|the counting rules]] before comparing a new batch. The checker reads private files locally. The handbook carries only the implementation and reviewed aggregate results.

![Papers with eligible text by section before and after parsing changes](assets/coverage.png)

The [[experiments/exp-0006|parser scan]] counts eligible passages. The [[experiments/exp-0010|nine-case replay]] measures actual suggestions. It took 852 seconds versus 459 and produced 542 suggestions versus 295. Initial highlights fell from 231 to 203.

## Independent statement runs

The first sample favored existing wiki topics. The second excluded matching normalized titles, URLs and DOIs. Host composition changed. Neither sample isolates the effect of a single code change.

| Measure | [[experiments/exp-0009]] | [[experiments/exp-0011]] |
| --- | ---: | ---: |
| Incoming articles | 100 | 65 |
| Full text / abstract | 39 / 51 | 17 / 39 |
| With suggestions | 80 | 49 |
| Verified but empty | 10 | 7 |
| Identity review / unavailable | 4 / 6 | 8 / 1 |
| Statements | 1,421 | 1,074 |
| Highlights | 1,230 | 582 |
| Closing abstract match in full texts | 5 / 39 | 13 / 17 |
| Closing match in abstracts | 47 / 51 | 29 / 39 |

A closing match touches either of the final two eligible abstract sentences. Those sentences can describe a limitation or registration detail. Check the actual thesis independently.

## Editorial calibration

One editor kept 46 of 50 guided highlights. Only four were unchanged. The 168 suggestions outside that selection had no decision. Active timing was missing, so an hourly figure cannot be reconstructed.

![Edited, unchanged and skipped decisions across three reviews](assets/decisions.png)

Use [[experiments/exp-0008|the calibration record]] to interpret the chart. The [[experiments/exp-0012|abstract pilot]] used two preselected reference passages per verified source. [Chart inputs and specifications](https://github.com/wikip-co/wikip-research-project/tree/main/diagrams) accompany all charts.

## Timed editorial comparisons

One editor completed [[experiments/exp-0022|31 wording screens]] and [[experiments/exp-0023|two outline screens]]. Total active time was 62 minutes and 52 seconds. Identical lists shared a screen.

| Selection and wording | Kept unchanged out of 24 | Edited | Skipped | Unsure | Median seconds per screen | Reference passages reached out of 16 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Current highlights | 18 | 4 | 2 | 0 | 60.6 | 12 |
| Position and standalone wording | 21 | 2 | 1 | 0 | 30.0 | 11 |
| Clef ranking and standalone wording | 22 | 2 | 0 | 0 | 29.5 | 11 |
| Position and verbatim wording | 2 | 16 | 5 | 1 | 143.5 | 11 |

The position rows isolate wording on the same ordered selections. One long review can dominate an hourly rate. The median gives each screen equal weight. A keep means the reviewer would leave the wording unchanged.

## Prior five-method comparison (EXP-0029)

The [[experiments/exp-0027|100-paper intake]] yielded 84 verified sources and 2,381 suggestions. One editor completed [[experiments/exp-0029|20 independent screens]] across five methods, keeping 57 of 72 unchanged in 1,668.68 active seconds.

| Method | Unchanged | Edited | Skipped | Active seconds |
| --- | ---: | ---: | ---: | ---: |
| Current | 11 | 1 | 0 | 219.04 |
| Clef | 10 | 1 | 0 | 122.01 |
| Position | 10 | 1 | 1 | 301.20 |
| Hybrid | 13 | 3 | 1 | 275.18 |
| Coverage | 13 | 4 | 3 | 751.26 |

The [[experiments/exp-0030|matched replay]], [[experiments/exp-0031|abstract recovery audit]], and [[experiments/exp-0032|rating overlap analysis]] motivated the larger unseen [[experiments/exp-0033|EXP-0033]] comparison above.
