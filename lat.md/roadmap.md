# Development roadmap

The goal is reliable, useful contributions with a manageable editorial workload. Start with the [[sessions|audit and implementation briefs]] and check [[status|current evidence]] before choosing work.

## What is already available

The desk can preview verified keeps across papers, reuse hierarchical headings and accept explicit page choices. [[decisions/adr-0017|The preview decision]] keeps comparison ratings, statement choices and article approval separate.

The [[experiments/exp-0029|completed comparison]] measured wording and inspection effort. One editor kept 57 of 72 statements unchanged. Four papers per method cannot establish a winner. Keep current highlights as the baseline. Balanced ranking, cleanup and extra abstract recovery remain optional.

The five priorities below describe future work. Each has a testable stopping point. Address a reproduced data loss, evidence integrity or approval bug before building on the affected behavior.

## 1. Complete article composition

Start in research-dashboard and research-pipeline. Inspect the preview, existing outline code and evidence export. Reuse markdown-wiki-tools and the publisher’s validation rules for article changes.

- Load the latest keeps for one destination and capture the base content revision. Let the editor reorder statements and move them between headings. Preserve specific subjects and the ordered parent path.
- Combine genuinely equivalent claims only after editorial confirmation. Retain every contributing source, range, archive digest and attribution. Keep distinct interventions, formulations, populations, outcomes and contradictory findings separate.
- Reuse duplicate DOI references. Compare existing page text and render an exact Markdown diff in an isolated checkout. Bind the approval to the reviewed diff and evidence versions. Invalidate it after any relevant change.
- Prepare one proposed change per approved page. Exercise pull request preparation with a mock transport. Live submission and publication require separate authorization.

**Done when** an isolated two-paper test can save, reopen, reorder, merge and undo a merge without losing a source. A repeated export gives the same diff. A stale save or changed article blocks submission. An ordinary keep cannot publish.

## 2. Resolve context and abbreviations

Build a paper-specific glossary in research-pipeline. Surface definitions and relevant excerpts in research-dashboard. Follow the [[editorial|editorial guide]] and inspect [[experiments/exp-0032|the cleanup replay]] before changing a rule.

Track named substances, abbreviations, intervention formulations, combination ingredients, animal and cell models, experimental group labels, comparator groups, populations, units and outcomes. Associate each definition with its evidence span. Respect scope when the same abbreviation has multiple meanings.

Prefer the abstract thesis, useful cited background in introductions, discussion and conclusions. Consult results and methods for missing context. Retain useful verified abstract-only claims with their coverage label. Avoid repetitive author framing. Keep uncertainty, negative findings, overall results alongside subgroups and clinically relevant sample sizes.

**Done when** fixtures cover undefined and conflicting abbreviations, combination treatments and group codes. Ambiguity remains visible for review. Compare wording against the original, report changes to previously unchanged keeps and test on fresh material before changing defaults.

## 3. Compare three ranking methods on unseen papers

Follow [[experiments/exp-0033|the proposed comparison]]. Target 60 different papers, 20 per method, with up to three suggestions each. Use current highlights, Clef and Balanced. Keep the previous five-method schedule and ballots intact.

The [[experiments/exp-0030|matched replay]] reached background in 40 papers versus 24 at three places. At four, Balanced missed eight closing spans relative to current. Inspect the actual thesis and missing qualifications independently of keyword counts.

Inspect the 18 [[experiments/exp-0031|recovered suggestions]] separately, especially the four formerly empty papers. Preserve the frozen first pass and measure added value, errors and cost. Never count a recovered passage as a human keep.

**Done when** a reproducible masked schedule passes isolation and replay checks, and the report accounts for every input. Distinguish a prepared trial from a completed human evaluation. Leave unavailable judgments pending. Report uncertainty and article mix alongside throughput.

## 4. Improve destination and taxonomy resolution

Start with markdown-wiki-tools, research-dashboard and research-pipeline. Follow [[decisions/adr-0016|the subject and heading decision]]. Use editor-confirmed relationships, aliases and the current content catalog.

Distinguish constituents, extracts, mixtures, derivatives and parent substances. Suggest likely pages and reusable heading paths, keeping the exact substance in the evidence record. Allow an explicit override, correction or unresolved choice. Record why each suggestion appeared.

Compare catalog matching with optional EmbeddingGemma Biomed reranking on independently labeled placement cases. Measure correct first choices, top-three coverage, wrong destinations, unresolved cases, latency and memory. [[experiments/exp-0007|Passage retrieval]] answers a separate question.

**Done when** an ambiguous or removed page cannot silently redirect evidence. Test corrected aliases, unexpected near matches and mixtures. Keep a working catalog-only path. Require measured placement benefits before enabling another model by default.

## 5. Measure the full publication workflow

Trace an incoming article through capture, archive verification, extraction, statement decisions, composition, page approval, proposed change, merge and verified delivery. Follow [[decisions/adr-0010|editorial effort]] and [[decisions/adr-0007|publication controls]].

Count unique approved page contributions per active editorial hour. Include reading, source checks, corrections, skips, assembly, repeated saves and final approval. Deduplicate shared intervals. Track verified published contributions separately, along with omissions, material errors, correction rates, time to delivery and operational failures.

Start with synthetic publication receipts. Preserve links between many papers and one page. Record missing timing as unknown. A commit, approval or successful build alone cannot establish that the intended page reached readers.

**Done when** an isolated end-to-end run reconciles each stage and correctly handles a rejection, retry, duplicate receipt and failed deployment. Report real approval and delivery rates only from independently verified events.

## Constraints across all five priorities

Retain the authoritative desk until the [[experiments/exp-0021|index recovery checks]] support a reversible migration and a measured operational benefit. Keep the earlier [[experiments/exp-0013|index experiment]] available for comparison.

Before adding a service, compare the simpler path on identical inputs. Include model load time, memory, contention and failure behavior. Respect [[decisions/adr-0011|inference scheduling]]. Keep live state, scores, private evidence and credentials outside the handbook.
