# Wikip research project

[How it works (start here)](https://wikip-co.github.io/wikip-research-project/how-it-works/) · [New session handoff](HANDOFF.md) · [Status](STATUS.md) · [Roadmap](ROADMAP.md) · [Integrated component guides](https://wikip-co.github.io/wikip-research-project/components/components/)

[Handbook](https://wikip-co.github.io/wikip-research-project/) · [System maps](https://wikip-co.github.io/wikip-research-project/architecture/) · [Decision register](https://wikip-co.github.io/wikip-research-project/decisions/decisions/) · [Experiment ledger](https://wikip-co.github.io/wikip-research-project/experiments/experiments/) · [Benchmarks](https://wikip-co.github.io/wikip-research-project/benchmarks/)

The engineering handbook for the thirteen repositories that turn scholarly alerts into verified, editor-approved updates to wikip.co. Start with [How the system works end-to-end](https://wikip-co.github.io/wikip-research-project/how-it-works/) for a plain-English walkthrough of the live pipeline and tuning loop.

![System architecture](lat.md/assets/architecture.png)

## Current state (production-ready codebase)

All five roadmap priorities, all confirmed audit fixes, and the [EXP-0033](records/EXP-0033.json) unseen three-method ranking comparison are complete:

- **Article composition ([ADR-0018](records/ADR-0018.json)):** Multi-paper drafts, reorder/merge/undo, publisher delta validation, `git apply --check`, and diff-SHA approval binding.
- **Paper glossary & prompts:** Deterministic source-backed glossary with opt-in desk apply; `Limitation` extraction recovered (`58 / 729` statements in EXP-0033 vs `0 / 2,381` in EXP-0027).
- **Solo-GPU ranking ([EXP-0033](records/EXP-0033.json) / [ADR-0020](records/ADR-0020.json)):** Sequential solo-GPU Clef-2 reached **264.9 useful statements/active hr** (78.8% unchanged, 0 flags) vs 161.1 (`current`) and 94.8 (`balanced`).
- **Taxonomy ([EXP-0034](records/EXP-0034.json) / [ADR-0019](records/ADR-0019.json)):** Catalog-first matching with confirmed editorial mappings and stale-destination checks; biomedical embeddings stay optional.
- **12-stage telemetry:** Split genuine vs simulated stage counts at `#system/workflow`. Live PR publication stays gated until separately authorized.

## Read the implementation

Open [the interactive graph](https://wikip-co.github.io/wikip-research-project/@ui/graph/) or follow a file or symbol in the [component directory](https://wikip-co.github.io/wikip-research-project/repositories/). Try [dashboard startup](https://wikip-co.github.io/wikip-research-project/@ui/code/research-dashboard/app.py/#lifespan). Select a linked comment to return to the guide. The directory keeps a GitHub link for the content repository.

## Local use

Use Python 3.11 or later, Git and Node 24. Run from a fresh clone of this repository. The pinned Lat CLI supports local semantic and lexical search. No model service or Lat UI server is required. Leave hosted embedding credentials unset to use local indexing.

```bash
npm ci --ignore-scripts
./scripts/validate
./scripts/search "Why did Clef-2 win EXP-0033?"
./scripts/benchmark EXP-0033
./scripts/status
./scripts/context
./scripts/doctor
```

The first query builds a local cache. The public site supports graph navigation. Search component graphs locally with the same CLI. Each query below runs in the selected checkout. Results from multiple graphs are grouped by repository.

```bash
./scripts/bootstrap
./scripts/check-components
./scripts/search --repo research-pipeline "glossary"
./scripts/search --all "expected-diff-sha256"
./scripts/snapshot
```

Bootstrap clones only missing repositories at detached locked commits. Existing clones stay on their current branches. It does not install services, credentials or the tools themselves. See the [pipeline setup](https://github.com/wikip-co/research-pipeline#quick-start) for that separate task. The content repository keeps its operational guide here because Markdown changes in that repository trigger website builds.

## Build a preview

```bash
./scripts/build-docs
python3 -m http.server 8877 --bind 127.0.0.1 --directory .lat-build
```

Open the project path `/wikip-research-project/` on the preview server. GitHub Actions verifies the public manifest, builds in a fresh directory and deploys only the generated project subtree. Linked source files are public in full. When a component checkout is absent, validation and builds fetch its pinned commit into temporary storage. Run `./scripts/bootstrap` once to keep checkouts available for offline builds and local code navigation.

## Contribute

Read [the contribution guide](CONTRIBUTING.md) for reproducible records, graph updates and diagram generation. The [publication boundary](SECURITY.md) applies to all files and Git history. See [the source register](records/) for machine-readable results. Each tool retains its own licensing terms. This handbook does not grant rights to source articles or third-party assets.
