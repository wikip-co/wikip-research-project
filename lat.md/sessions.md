# Two sessions for the next release

Run the audit first. Give the second session the audit report and the revisions it checked. The [[roadmap|five priorities]] and [[status|current work]] are shared by both sessions.

## Start both sessions here

Work from the parent checkout. Read AGENTS.md, HANDOFF.md, STATUS.md, README.md, CONTRIBUTING.md and SECURITY.md. Run the following before drawing conclusions about current readiness.

```bash
./scripts/context
./scripts/doctor
./scripts/status
./scripts/search "editorial comparison"
```

Compare local branches, working trees and installed tools with the revision lock. Preserve existing edits. Read the relevant guides and source at the revisions under test. Keep raw reports, evidence and credentials private. Record the exact revisions and observed limits.

## Session 1 · Independent audit

Verify what the project actually does. Cover the parent and every component in the [[repositories|component directory]]. Inspect the current implementation and test each documented contract, including optional and failure paths.

1. Make a matrix with one row per repository and each cross-repository handoff. Include claimed behavior, owning code, exact check, expected and observed result, status and evidence. Distinguish passed, failed, blocked and untested checks.
2. Run applicable tests, CLI checks and fixture replays. Trace an alert and an ad hoc URL through capture, identity verification, archive receipts, study classification, generation, review, placement, publication planning and site preparation. Test abstract-only and full-text routes.
3. Exercise wrong-source and changed-file rejection, duplicates, unavailable models, timeouts, retries, interrupted jobs, stale concurrent edits, backup restoration, heading moves, citation integrity and withheld approval. Check desktop and mobile workflows against isolated state.
4. Reconcile diagrams, docs, service definitions, installed versions, code defaults and measured results. Reproduce important aggregates when the inputs exist. Record what cannot be reproduced and why.
5. Look for redundant responsibilities, dead options, repeated parsing, avoidable inference calls and unnecessary storage or services. Check downstream callers, public contracts and recovery behavior before recommending removal. Measure cost and complexity where possible.
6. Rank findings by impact and confidence. Give each a stable identifier, repository and file location, minimal reproduction, expected and actual outcome, proposed fix, regression test and rollback approach. Separate confirmed defects from hypotheses and optional improvements.

**Deliverable** — Write the audit to `$XDG_STATE_HOME/wikip-research-project/audit.md` using the standard `$HOME/.local/state` fallback. Preserve any earlier report under a dated name. Keep private reports outside Git. Return its location, a sanitized summary, coverage gaps, baseline measurements and the first bounded implementation task. Leave production behavior unchanged during the audit.

## Session 2 · Implementation

Read the audit and recheck its highest-impact evidence against current revisions. Fix confirmed blockers first. Then work through the [[roadmap|priorities in order]]. If the audit is absent, establish a targeted baseline and proceed with independently verifiable work.

1. Begin with a private two-paper composition fixture. Carry one approved proposed diff through a simulated publisher. Test stale evidence, preserved attribution and reversible edits.
2. Add evidence-backed definitions and group context with conservative fallbacks. Compare output against the original before changing any default.
3. Prepare [[experiments/exp-0033|the new three-method evaluation]]. The old runner assigns five methods. Verify that the new configuration cannot overwrite existing schedules, keys or votes. Keep real editorial judgments pending for the reviewer.
4. Improve placement with confirmed relationships. Benchmark optional semantic matching separately. Preserve manual control and catalog-only operation.
5. Instrument the approval and delivery path. Verify aggregation using simulated events, including failures. Keep simulated outcomes separate from human decisions and live receipts.

Prefer a smaller implementation that passes the same behavioral tests. Use small reversible commits in the owning repositories. For every change, report before and after behavior, tests, remaining risks and the next step. Continue independent work while a specific dependency is unavailable.

## Verification and boundaries

Use synthetic fixtures or consistent private copies. Check that database paths, workers and external transports are isolated before exercising writes.

Do not modify live votes, alerts, model services, accounts, public archives or encyclopedia pages as part of these briefs.

Run the relevant component suites and the following documentation checks. The component check validates handbook graphs. It does not run application tests.

```bash
./scripts/check-components
python3 scripts/components.py verify
./scripts/validate
./scripts/build-docs
```

Follow the [contribution procedure](https://github.com/wikip-co/wikip-research-project/blob/main/CONTRIBUTING.md) for changed code links, guides, manifests and revision locks. Record new measurements separately. Keep public examples synthetic or aggregated. Obtain explicit authorization for external publication.
