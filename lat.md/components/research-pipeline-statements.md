# Private statement extraction

The private batch path in [[research-pipeline/evals/section_batch.py#measure]] checks every quote against the normalized source before saving a review packet.

## No model suggestions

When the verified abstract yields no statements, [[research-pipeline/evals/statements.py#abstract_lead]] may offer one source sentence. The title and closing sentence must identify a known item. An enzyme bearing its name is insufficient.

Run [[research-pipeline/tests/test_statements.py#Statements]] after changing the subject or sentence rules. Compare [the experiment ledger](https://wikip-co.github.io/wikip-research-project/experiments/experiments/) with the new run.

## Reading priority

[[research-pipeline/evals/statements.py#highlight]] ranks candidates for an initial reading list. Inspect the full list for missed background claims. A suspect abbreviation expansion remains visible outside the highlights.

The controller in [[research-pipeline/lib/controller.py#check_source]] handles source eligibility before this path. Recheck the source when coverage or identity changes.

[Source at 22ad6c87ac](https://github.com/wikip-co/research-pipeline/blob/22ad6c87ac588c635470fd1c275f939985b30aa8/lat.md/statements.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
