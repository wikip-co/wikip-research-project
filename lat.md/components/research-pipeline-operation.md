# From verified source to an editorial decision

Choose the entry point according to the intended side effects.

[[research-pipeline/bin/research-test]] drives a single test. [[research-pipeline/bin/research-autopilot]] handles queue-level selection. Inspect the environment, content revision and policy inputs before either command. The project bootstrap clones sources. The separate [[research-pipeline/scripts/bootstrap.sh]] installer can change tool installations and local configuration.

[[research-pipeline/lib/controller.py#Job]] connects intake, archive verification, study classification and target discovery. Read the result action and disposition even after a successful process exit. A hold may be the intended outcome. An identity disagreement must be resolved before using the text.

## Troubleshooting and verification

Follow [[research-pipeline/evals/intake.py#capture]] for a private capture and [[research-pipeline/evals/section_batch.py#measure]] for suggestions.

Confirm DOI, archive hash, coverage, normalized quote and range before judging the proposed wording. Read [[research-pipeline-statements]] for the ranking rules.

The page route checks findings in [[research-pipeline/lib/findings.py]] and keeps the review binding in [[research-pipeline/lib/review.py]]. Compare the exact base and proposed diff before approving any delivery. An edited quote, changed source or changed destination requires a new check.

See [[research-pipeline-diagrams|the system views]] and [[research-pipeline|the component overview]].

## Run a private comparison

Use [[research-pipeline/evals/paired_statements.py#prepare]] on a frozen abstract-only batch. Store the trial files outside Git. The comparison reads the same verified suggestion pool in every arm.

Supply blind.json, the ordered scores from section_batch, batch/caseNNN/sections and anchors.json. Select reference spans before inspecting the ranked output. Each string case number maps to a list of distinct zero-based positions in the collected abstract sentences. Start the local Clef service separately. Run `python3 evals/paired_statements.py "$RUN" "$RATINGS"` with a new destination. Keep the answer key separate from the reviewer.

[[research-pipeline/evals/statement_index.py#read_desk]] reads a consistent copy of the private desk with the original verified packets still available. Run `python3 evals/statement_index.py "$COPY" "$MIRROR"` to replay the history twice. Use a new private directory. The default outlines contain only current keeps. A diagnostic run with pending statements must remain separate from the editor sample.

## Heading review

On a new private mirror add `--group-topics` to normalize simple heading variants within a subject. [[research-pipeline/evals/statement_index.py#heading]] leaves every original record intact.

Add `--suggest-topics` in an environment with the pinned local biomedical encoder and its dependencies for a separate list of nearby headings. [[research-pipeline/evals/statement_index.py#nearby]] returns up to five pairs per subject. Similar headings may describe different populations, treatments or outcomes. Inspect the evidence before organizing them together.

See [[research-pipeline-statements|reading options and independent comparison]] for the private evaluation procedure.

[Source at 4cfa87e8b4](https://github.com/wikip-co/research-pipeline/blob/4cfa87e8b4b5236b7261195f03770c56f5c061f0/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
