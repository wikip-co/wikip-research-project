# Operating guide

The project root coordinates independent Git clones. Existing component checkouts and private evidence stay in place. Installing the handbook does not configure a mail account or start a model.

## Check the workspace

Use the [checkout guide](https://github.com/wikip-co/wikip-research-project#local-use) for the pinned CLI. Run `./scripts/status` and `./scripts/doctor` before starting a batch or changing a component.

The workspace bootstrap clones missing components at locked revisions. Follow the [controller setup](https://github.com/wikip-co/research-pipeline#quick-start) for standalone tools and optional browser scraping. Configure credentials only in the operator environment.

## Inspect and maintain intake

Check the selected queue and existing DOI references before requesting fresh captures. `scholar-alerts repair-dois` normalizes legacy `/full`, `/abstract`, and `.pdf` DOI suffixes safely with a verified backup.

Separate message counts from article counts so repeated alerts preserve human triage. Use [scholar-scraper](https://github.com/wikip-co/scholar-scraper) to distinguish verified full text, previews, and challenges; SSRF redirect checks and a 25 MB response cap protect every capture.

## Run a production batch (solo-GPU order)

Run Qwen4 extraction and Clef-2 ranking one after the other so neither model competes for VRAM ([[decisions/adr-0011|ADR-0011]], [[decisions/adr-0020|ADR-0020]]).

1. Confirm the reconciled `research-llm` systemd profile binds strictly to loopback, then start `research-llm` and extract statements for your selected batch.
2. Stop `research-llm` cleanly when extraction completes.
3. Start `clef2-llm` solo on the GPU to rank top-3 statements per paper (~8.7 seconds per paper), then stop `clef2-llm`.
4. If `clef2-llm` is stopped or unavailable, the desk falls back cleanly to `current` highlights without losing any extracted statements.

## Review, compose, and approve in the desk

Run [research-dashboard](https://github.com/wikip-co/research-dashboard) on a trusted network only; anyone who can reach the running desk can operate it.

1. Triage statements (Keep / Edit / Skip) and use **Apply glossary suggestion** when an acronym needs its verified source definition.
2. Open **Composition** to combine keeps from multiple papers under headings, reorder or merge equivalent claims, and inspect the exact Markdown diff.
3. Approve the diff (which binds to `expected-diff-sha256` and runs publisher delta validation plus `git apply --check`), then generate a mock proposal (`simulated: true`) before authorizing a live GitHub PR.
4. Check `#system/workflow` to inspect genuine vs simulated counts across all twelve lifecycle stages.

## Diagnose a mismatch

Check the DOI, title, coverage label, archive hash, and quote offsets in that order. A changed source must receive fresh verification before replaying decisions.

If a composition save returns HTTP 409, a keep or the underlying wiki page changed since you loaded the draft; reload the latest revision and re-verify the diff. If a pull request fails `content` lint, fix only the newly introduced undefined footnote, invalid frontmatter, or missing title flagged by the workflow.

## Confirm delivery

Verify the approved diff SHA, the pull request receipt, the merge commit on `content`, and the live rendered page on `wikip.co` independently.

`content` runs `.github/workflows/markdown-lint.yml` on every pull request and dispatches `wikip.co` builds on merge to `main`. Record genuine PR, merge, and deployment receipts into telemetry separately from mock proposals.

## Check readiness without starting services

Run `./scripts/context` to compare branches against the revision lock and `./scripts/doctor` for local prerequisites without starting workers or reading mail.

Doctor checks CLI presence, directory and policy prerequisites, model weight cache, reconciled user unit state, and loopback endpoints. A stopped on-demand GPU service is normal between batches. See [[components/research-dashboard-operation|dashboard guide]] for disposable-state testing.
