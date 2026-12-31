# Contributing

Use an issue for work that crosses repositories. In the implementation pull request, link the relevant experiment, decision and affected components. Keep public examples synthetic or aggregated.

## Record a decision

Add the next available ADR JSON under `records/`. Follow the fields in ADR-0008. Use a date, status, decision, alternatives, cost and concrete reason to revisit it. Reference registered tools and experiment IDs. Preserve earlier decisions and mark superseded entries explicitly.

## Run a comparison

Start with an EXP record in the form of EXP-0012. Keep proposed results empty. Define the primary metric, sampling exclusions, unit of analysis and stop criteria before collecting evidence. Freeze exact software revisions with `scripts/snapshot` in a clean workspace. Record the input digest, backend, model, settings, hardware class and relevant tool versions. Keep raw captures private.

Use identical inputs for paired comparisons. Record coverage, failure counts, denominators and time boundaries. Freeze the first result before a retry. Keep diagnostics separate. Store only reviewed numeric aggregates and non-sensitive provenance in the public record. Missing historical metadata stays unknown. Private benchmark inputs cannot be reconstructed from a hash.

The benchmark command reads the ledger. It never launches models, downloads papers or changes editorial state. Use the [controller evaluation tools](https://github.com/wikip-co/research-pipeline/tree/main/evals) in a separate private working directory for real trials.

## Refresh generated documents

Edit the JSON records or workspace manifest, then regenerate the Markdown. For a revision update, compare the snapshot to the lock before deliberately updating the lock. The lock is a workspace snapshot, independent of historical experiments.

```bash
python3 scripts/registry.py --write
git add records/ workspace/repositories.json workspace/revisions.lock.json lat.md/
git diff --cached
scripts/validate --refresh
git add workspace/public-files.json
scripts/build-docs
```

Review the changed bytes, filenames and images before refreshing the allowlist. The manifest incorporates tracked working files, including newly staged paths. Stage the exact reviewed versions, rerun checks and submit a focused PR. Never add nested clones or evaluation folders. Lat can warn about missing init metadata. The CLI operates without global hooks.

## Regenerate diagrams

Place [diagram-generator](https://github.com/anthonyrussano/diagram-generator/tree/6d75738) and [chart-generator](https://github.com/anthonyrussano/chart-generator/tree/cbd3184) beside this checkout or set DIAGRAM_GENERATOR and CHART_GENERATOR. Use a container engine, uv, rsvg-convert and the statechart prerequisites documented by the generator.

Run `scripts/render-diagrams`. It writes fresh copies to a unique ignored directory and leaves the reviewed assets in place. Inspect the model report, graph labels and chart totals. Keep editable inputs, SVGs and the checked statechart report in diagrams. Place reviewed PNGs in lat.md/assets and refresh the publication manifest. PNG metadata and renderer identifiers can vary.
