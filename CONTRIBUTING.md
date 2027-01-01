# Contributing

Use an issue for work that crosses repositories. In the implementation pull request, link the relevant experiment, decision and affected components. Keep public examples synthetic or aggregated.

## Record a decision

Add the next available ADR JSON under `records/`. Follow the fields in ADR-0008. Use a date, status, decision, alternatives, cost and concrete reason to revisit it. Reference registered tools and experiment IDs. Preserve earlier decisions and mark superseded entries explicitly.

## Run a comparison

Start with an EXP record in the form of EXP-0012. Keep proposed results empty. Define the primary metric, sampling exclusions, unit of analysis and stop criteria before collecting evidence. Freeze exact software revisions with `scripts/snapshot` in a clean workspace. Record the input digest, backend, model, settings, hardware class and relevant tool versions. Keep raw captures private.

Use identical inputs for paired comparisons. Record coverage, failure counts, denominators and time boundaries. Freeze the first result before a retry. Keep diagnostics separate. Store only reviewed numeric aggregates and non-sensitive provenance in the public record. Missing historical metadata stays unknown. Private benchmark inputs cannot be reconstructed from a hash.

The benchmark command reads the ledger. It never launches models, downloads papers or changes editorial state. Use the [controller evaluation tools](https://github.com/wikip-co/research-pipeline/tree/main/evals) in a separate private working directory for real trials.

### Verify a private section batch

After `scripts/bootstrap`, point the local checker at a private directory with the frozen `blind.json` list, the ordered JSON lines from section_batch in `scores`, and `batch/caseNNN/sections/` for each processed source. Keep that directory outside the public tree.

```bash
scripts/summarize-batch "$PRIVATE_RUN" --compare EXP-0011
```

Omit `--compare` to inspect a new batch. The command prints the input hash and numeric aggregates. It checks case order and recorded outcomes, then checks each processed DOI, archive receipt, desk digest, highlight count and exact quote against the saved normalized text. It uses the local research-pipeline digest implementation. It does not fetch archives, assess factual accuracy or recompute the parser-dependent closing-sentence metric. The comparison covers only the emitted fields. Review the results before adding them to a record.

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

## Update the component sites

Each component owns its Lat documents, diagrams and `docs/public-files.json`. Keep the publication workflow pinned to the reviewed reusable workflow. The workflow checks out a specific builder revision and deploys only the validated static subtree on main. No local backend is part of Pages.

A link such as `[[app.py#lifespan]]` includes the entire file. To add a backlink, place `# @lat: [[lat.md/operation#Start a private review desk]]` directly above the Python definition. Use the exact heading. The integrated build qualifies the path and the backlink with the repository name. Shell and plain text links open inline through a small graph adapter for Lat 0.13. The reviewed skill Markdown becomes a handbook document.

1. Stage the changed guide, diagram or linked source in its own repository. Run Lat check in that checkout. Inspect all text, images and code links before approving the file list.
2. From the parent run `python3 scripts/components.py manifest "$COMPONENT"`. This reads the staged Git tree. Read the complete changed files before staging the new manifest in the component. Repeat for source edits even if the guide did not change. Commit the reviewed changes there.
3. Run `python3 scripts/components.py build "$COMPONENT"` at the committed component revision. Inspect the standalone preview in .lat-build. Push the approved commit and verify the Pages deployment.
4. Confirm all component trees are clean. Review `scripts/snapshot` and update workspace/revisions.lock.json deliberately. Run `python3 scripts/components.py assemble` and `python3 scripts/components.py verify` to import the locked guide copies and compare their bytes. Inspect removals explicitly if files were retired.
5. Regenerate the directory and work pages with `python3 scripts/registry.py --write`. Follow the public manifest steps above. Compare the live version links with the recorded revisions.

The handbook publishes its own registry and batch checker from the staged versions in `scripts/`. Stage changes to those files before refreshing the parent manifest. Run `scripts/validate --build` to validate and render in a single temporary workspace. A clean checkout fetches missing public components by commit. Existing clones must contain the locked objects.

Keep the integrated guides generated. A standalone site follows its own main branch. The handbook remains at its recorded combination until the next reviewed import. The content repository has no Lat publishing workflow.

## Hand off active work

Set the date, phase, owners, next actions, open questions and relevant records in workspace/active-work.json. A recorded state describes the last evaluation. Run scripts/context to observe current branches and scripts/doctor to observe local dependencies. Both accept --json. Only --github contacts GitHub and only --private reads the private queue counts. Keep these outputs local.

## Exercise the private index

With the locked pipeline checkout and a consistent private copy of the desk database, run `./scripts/exercise-index "$DESK_COPY"`. Referenced packet directories must remain accessible. The command creates a temporary mirror, interrupts an import, replays the input, races two saves against one version, restores a backup and checks the result. It writes no live decisions. Private trial ratings remain a separate database.
