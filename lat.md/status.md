# Current engineering work

Audit the integrated workflow, then implement the five production priorities · 2027-01-01

## Next actions

These priorities reflect recorded evidence. Check the live desk before assuming a review is still pending.

### Preview kept evidence across papers and keep comparison decisions separate

[[decisions/adr-0017|ADR-0017]] · 1 · Private preview available.

Build reversible multi-paper composition, citation reuse, an exact page diff and approval tied to evidence and base revision. Test a single proposed change in isolation.

Owners include research-dashboard, research-pipeline, markdown-wiki-tools, wiki-research-publisher.

### How much of the alternative reading list has an actual rating

[[experiments/exp-0032|EXP-0032]] · 2 · Contextual corrections still need review.

Build a source-backed glossary for abbreviations, experimental groups, populations and comparators. Check the 18 recovered suggestions separately, including the four previously empty cases.

Owners include research-pipeline, research-dashboard.

### Three-place ranking on previously unseen articles

[[experiments/exp-0033|EXP-0033]] · 3 · New comparison proposed.

Prepare 60 unseen papers for current, Clef and Balanced at three places. Keep the five-method replication frozen. Collect independent human decisions before choosing defaults.

Owners include research-pipeline, research-dashboard.

### Separate the page subject from its heading path

[[decisions/adr-0016|ADR-0016]] · 4 · Page overrides and hierarchical headings available.

Test confirmed aliases and relationships, ambiguous mixtures and stale choices. Compare catalog-only placement with optional biomedical embeddings.

Owners include markdown-wiki-tools, research-dashboard, research-pipeline.

### Editorial effort

[[decisions/adr-0010|ADR-0010]] · 5 · Statement effort measured.

Measure approved contributions per active hour across the whole workflow. Reconcile delivery separately. Start with simulated receipts and failures.

Owners include research-dashboard, research-pipeline, wiki-research-publisher, content, wikip.co.

### Statement index recovery

[[experiments/exp-0021|EXP-0021]] · offline restore and competing writes verified.

Keep the live desk authoritative. Test production-scale durability and plan reversible cutover only if the offline index proves useful.

Owners include research-pipeline.

### Biomedical passage retrieval

[[experiments/exp-0007|EXP-0007]] · passage judgments incomplete.

Complete independent judgments before changing retrieval defaults.

Owners include research-dashboard, research-pipeline.

## Known limits

Review these before interpreting a result.

- Exact source matches do not establish paraphrase fidelity.
- Some abbreviated names still require context checks.
- Balanced lists can miss closing passages at four slots. Human effort and fidelity for this option remain unmeasured.
- The independent pool used no explicit limitation labels. Check whether qualifications survive and improve extraction of distinct negative findings.

## Recent decisions and experiments

These records explain the current priorities.

[[experiments/exp-0033|EXP-0033]] · [[decisions/adr-0017|ADR-0017]] · [[experiments/exp-0029|EXP-0029]] · [[experiments/exp-0030|EXP-0030]] · [[experiments/exp-0031|EXP-0031]] · [[experiments/exp-0032|EXP-0032]] · [[experiments/exp-0028|EXP-0028]] · [[decisions/adr-0016|ADR-0016]] · [[experiments/exp-0027|EXP-0027]] · [[decisions/adr-0015|ADR-0015]] · [[experiments/exp-0024|EXP-0024]]
