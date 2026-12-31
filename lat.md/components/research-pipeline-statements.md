# Private statement extraction

The private batch path in [evals/section_batch.py#measure](https://github.com/wikip-co/research-pipeline/blob/1f687782728abaa5e2c1034110fd11cd55665b46/evals/section_batch.py#L37) checks every quote against the normalized source before saving a review packet.

## No model suggestions

When the verified abstract yields no statements, [evals/statements.py#abstract_lead](https://github.com/wikip-co/research-pipeline/blob/1f687782728abaa5e2c1034110fd11cd55665b46/evals/statements.py#L580) may offer one source sentence. The title and closing sentence must identify a known item. An enzyme bearing its name is insufficient.

Run [tests/test_statements.py#Statements](https://github.com/wikip-co/research-pipeline/blob/1f687782728abaa5e2c1034110fd11cd55665b46/tests/test_statements.py#L13) after changing the subject or sentence rules. Compare [the experiment ledger](https://wikip-co.github.io/wikip-research-project/experiments/experiments/) with the new run.

## Reading priority

[evals/statements.py#highlight](https://github.com/wikip-co/research-pipeline/blob/1f687782728abaa5e2c1034110fd11cd55665b46/evals/statements.py#L535) ranks candidates for an initial reading list. Inspect the full list for missed background claims. A suspect abbreviation expansion remains visible outside the highlights.

The controller in [lib/controller.py#check_source](https://github.com/wikip-co/research-pipeline/blob/1f687782728abaa5e2c1034110fd11cd55665b46/lib/controller.py#L30) handles source eligibility before this path. Recheck the source when coverage or identity changes.

[Source at 1f68778272](https://github.com/wikip-co/research-pipeline/blob/1f687782728abaa5e2c1034110fd11cd55665b46/lat.md/statements.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
