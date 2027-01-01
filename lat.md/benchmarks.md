# Reading the benchmarks

The unit of measurement changed from a page draft to a statement. Compare like units and keep the original first outcome when a later diagnostic recovers an article.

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

Use [[experiments/exp-0008|the calibration record]] to interpret the chart. The [[experiments/exp-0012|abstract pilot]] used two preselected reference passages per verified source. [Chart inputs and specifications](https://github.com/wikip-co/wikip-research-project/tree/main/diagrams) accompany both charts.


## Timed editorial comparisons

One editor completed [[experiments/exp-0022|31 wording screens]] and [[experiments/exp-0023|two outline screens]]. Total active time was 62 minutes and 52 seconds. Identical lists shared a screen.

| Selection and wording | Kept unchanged out of 24 | Edited | Skipped | Unsure | Median seconds per screen | Reference passages reached out of 16 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Current highlights | 18 | 4 | 2 | 0 | 60.6 | 12 |
| Position and standalone wording | 21 | 2 | 1 | 0 | 30.0 | 11 |
| Clef ranking and standalone wording | 22 | 2 | 0 | 0 | 29.5 | 11 |
| Position and verbatim wording | 2 | 16 | 5 | 1 | 143.5 | 11 |

The position rows isolate wording on the same ordered selections. One long review can dominate an hourly rate. The median gives each screen equal weight. A keep means the reviewer would leave the wording unchanged. Independent checks of factual accuracy and omissions are still needed.

## Independent editorial comparison

The [[experiments/exp-0027|100-paper intake]] yielded 84 verified sources and 2,381 suggestions. One editor completed [[experiments/exp-0029|20 independent screens]] across five methods. Each method received two abstracts and two full texts.

| Method | Unchanged | Edited | Skipped | Active seconds |
| --- | ---: | ---: | ---: | ---: |
| Current | 11 | 1 | 0 | 219.04 |
| Clef | 10 | 1 | 0 | 122.01 |
| Position | 10 | 1 | 1 | 301.20 |
| Hybrid | 13 | 3 | 1 | 275.18 |
| Coverage | 13 | 4 | 3 | 751.26 |

The reviewer kept 57 of 72 unchanged in 1,668.68 active seconds. Different papers and one long screen limit comparisons. These decisions measure wording preference. They do not authorize an article edit.

The [[experiments/exp-0030|matched replay]] measured selection on frozen inputs. In the [[experiments/exp-0032|rating overlap analysis]], 25 of 57 Balanced selections at three places had never been rated. The [[experiments/exp-0031|abstract recovery audit]] repeated 18 additions across 12 papers. These are separate diagnostics.

See [[experiments/exp-0033|the proposed independent trial]] and the [[roadmap|development priorities]] before preparing another comparison.
