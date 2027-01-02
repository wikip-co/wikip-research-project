# Start a new research session

Start in this directory. A sibling clone contains its own Git history. The parent lock records a tested combination across all thirteen component repositories, while `./scripts/doctor` reports live host readiness.

## Current baseline

All five development priorities, all confirmed audit blockers (AUD-001 through AUD-020), live host reconciliation (`research-llm` loopback-only, `alerts.db` repaired and compacted, `wikip.co` live links fixed, `content` PR lint active), and the unseen three-method ranking trial ([EXP-0033](records/EXP-0033.json)) are complete.

- Read [How the system works end-to-end](lat.md/how-it-works.md) first for a scannable map of both the 8-stage production conveyor and the separate tuning loop.
- [ADR-0020](records/ADR-0020.json) adopts sequential solo-GPU Clef-2 ranking at three places when available (264.9 useful statements/active hr, 78.8% unchanged, 0 flags), with deterministic fallback to `current` highlights and `balanced` retired from default recommendations.
- Live encyclopedia PR creation stays intentionally gated behind explicit authorization; mock composition proposals remain `simulated: true` until authorized.

## Verify the starting point

1. Read [current work](STATUS.md), [How it works](lat.md/how-it-works.md), [editorial guidance](lat.md/editorial.md) and the [roadmap](ROADMAP.md). Run `./scripts/context` to compare branches with the lock and check for local work.
2. Run `./scripts/doctor` for local prerequisites. Add `--private` for read-only queue counts on an authorized workstation. Add `--github` to check open PRs or active GitHub auth. Keep reports local.
3. Read the [component directory](lat.md/repositories.md) and component guides. Use `./scripts/search "topic"` for project decisions and `./scripts/search --all "topic"` for implementation detail.
4. Separate a missing prerequisite, a stopped optional GPU service (normal between batches), and a failing active service. Do not start GPU services or run a live job as an onboarding check.
5. Respect the five distinct publication stages: a statement keep, a composed draft, an approved diff (`expected-diff-sha256`), a pull request, and a verified reader-visible deployment on `wikip.co`. Preserve null results, uncertainty, exact formulations, population, species and attribution.
6. Before ending a change, record the matching decision or experiment, update `workspace/active-work.json`, refresh manifests and lock, run `./scripts/validate` and `./scripts/build-docs`, and verify affected sites.

## Next production steps

1. Run a bounded production intake batch in solo-GPU order: Qwen4 extraction (`research-llm`) → stop Qwen4 → Clef-2 top-3 ranking (`clef2-llm`) → stop Clef-2.
2. Review statements in the desk, opt into glossary expansions where helpful, compose a multi-paper diff, and verify the mock proposal receipt.
3. Authorize live `wiki-research-publisher` PR creation for your first approved diff, verify `content` PR lint passes, merge, confirm `wikip.co` deploys cleanly, and record genuine receipts in `#system/workflow`.

See [contribution instructions](CONTRIBUTING.md) for updating the lock and importing guides. Private sources, contacts and decisions must stay outside Git.
