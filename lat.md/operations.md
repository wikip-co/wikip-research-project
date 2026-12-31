# Operating guide

The project root coordinates independent Git clones. Existing component checkouts and private evidence stay in place. Installing the handbook does not configure a mail account or start a model.

## Check the workspace

Use the [checkout guide](https://github.com/wikip-co/wikip-research-project#local-use) for the pinned CLI. Run the status command before changing a component. Record the exact revision set for every comparison.

The workspace bootstrap clones missing components at locked revisions. Follow the [controller setup](https://github.com/wikip-co/research-pipeline#quick-start) for the standalone tools and optional browser backend. Configure credentials only in the operator environment.

## Inspect intake

Check the selected queue and existing DOI references before requesting a fresh capture. Separate message counts from article counts. An interrupted sync can be resumed from committed batches. Repeated messages should preserve human triage.

Use the [scraper](https://github.com/wikip-co/scholar-scraper) to distinguish verified full text, a preview and a challenge. Browse is one retrieval backend. A registry abstract requires independent identity checks. Final backend counts omit earlier attempts.

## Run a private sample

Use the [dashboard setup](https://github.com/wikip-co/research-dashboard) on a trusted network. Anyone who can reach the running desk can operate it. Keep the application and its data off the public documentation host.

Choose **New run → Selected batch → Extract private statements only** and start with one article. Verify the normalized source, coverage, highlights and expanded suggestions. The optional daily process requires an already available model and spare review capacity.

## Diagnose a mismatch

Check the DOI, title, coverage label, archive hash and quote offsets in that order. A changed source must receive fresh verification. Preserve prior decisions and the original frozen results before replaying an input.

If a draft looks empty, inspect flattened headings, repeated table labels and abbreviation lists. If a page already cites the DOI, check whether the proposed outcome adds distinct information. Review changes in an isolated content checkout.

## Confirm delivery

Verify the proposed diff and its independent approval. Confirm a merge in the content repository, then inspect the generated page and citations. Reconcile duplicate proposals against the published source and retain genuinely different contributions.

## Check readiness without starting services

Run `./scripts/context` to compare current branches with the revision lock and `./scripts/doctor` for the local environment. See the [session handoff](https://github.com/wikip-co/wikip-research-project/blob/main/HANDOFF.md) for optional checks.

Doctor reads simple configuration assignments without executing a shell file. It checks CLI presence, directory and policy prerequisites, model weight cache, user unit state and loopback endpoints. It never starts a worker, submits a model request or reads mail. Command presence alone cannot establish authentication. A stopped on-demand service can be normal.

The [[components/research-dashboard-operation|dashboard guide]] covers the virtual environment, state, private configuration and startup. Starting the desk initializes a database and a job worker. Use a disposable state directory for tests.
