# From verified source to an editorial decision

Choose the entry point according to the intended side effects.

[bin/research-test](https://github.com/wikip-co/research-pipeline/blob/1f687782728abaa5e2c1034110fd11cd55665b46/bin/research-test) drives a single test. [bin/research-autopilot](https://github.com/wikip-co/research-pipeline/blob/1f687782728abaa5e2c1034110fd11cd55665b46/bin/research-autopilot) handles queue-level selection. Inspect the environment, content revision and policy inputs before either command. The project bootstrap clones sources. The separate [scripts/bootstrap.sh](https://github.com/wikip-co/research-pipeline/blob/1f687782728abaa5e2c1034110fd11cd55665b46/scripts/bootstrap.sh) installer can change tool installations and local configuration.

[lib/controller.py#Job](https://github.com/wikip-co/research-pipeline/blob/1f687782728abaa5e2c1034110fd11cd55665b46/lib/controller.py#L240) connects intake, archive verification, study classification and target discovery. Read the result action and disposition even after a successful process exit. A hold may be the intended outcome. An identity disagreement must be resolved before using the text.

## Troubleshooting and verification

Follow [evals/intake.py#capture](https://github.com/wikip-co/research-pipeline/blob/1f687782728abaa5e2c1034110fd11cd55665b46/evals/intake.py#L19) for a private capture and [evals/section_batch.py#measure](https://github.com/wikip-co/research-pipeline/blob/1f687782728abaa5e2c1034110fd11cd55665b46/evals/section_batch.py#L37) for suggestions.

Confirm DOI, archive hash, coverage, normalized quote and range before judging the proposed wording. Read [[research-pipeline-statements]] for the ranking rules.

The page route checks findings in [lib/findings.py](https://github.com/wikip-co/research-pipeline/blob/1f687782728abaa5e2c1034110fd11cd55665b46/lib/findings.py) and keeps the review binding in [lib/review.py](https://github.com/wikip-co/research-pipeline/blob/1f687782728abaa5e2c1034110fd11cd55665b46/lib/review.py). Compare the exact base and proposed diff before approving any delivery. An edited quote, changed source or changed destination requires a new check.

See [[research-pipeline-diagrams|the system views]] and [[research-pipeline|the component overview]].

## Run a private comparison

Use [evals/paired_statements.py#prepare](https://github.com/wikip-co/research-pipeline/blob/1f687782728abaa5e2c1034110fd11cd55665b46/evals/paired_statements.py#L81) on a frozen abstract-only batch. Store the trial files outside Git. The comparison reads the same verified suggestion pool in every arm.

Supply blind.json, the ordered scores from section_batch, batch/caseNNN/sections and anchors.json. Select reference spans before inspecting the ranked output. Each string case number maps to a list of distinct zero-based positions in the collected abstract sentences. Start the local Clef service separately. Run `python3 evals/paired_statements.py "$RUN" "$RATINGS"` with a new destination. Keep the answer key separate from the reviewer.

[evals/statement_index.py#read_desk](https://github.com/wikip-co/research-pipeline/blob/1f687782728abaa5e2c1034110fd11cd55665b46/evals/statement_index.py#L22) reads a consistent copy of the private desk with the original verified packets still available. Run `python3 evals/statement_index.py "$COPY" "$MIRROR"` to replay the history twice. Use a new private directory. The default outlines contain only current keeps. A diagnostic run with pending statements must remain separate from the editor sample.

[Source at 1f68778272](https://github.com/wikip-co/research-pipeline/blob/1f687782728abaa5e2c1034110fd11cd55665b46/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
