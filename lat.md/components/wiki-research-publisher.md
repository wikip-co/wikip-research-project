# wiki-research-publisher

Validate research plans, render safe Markdown diffs, and publish or revise isolated draft pull requests.

## What it owns

Turns a verified source packet and editorial plan into a checked Markdown patch and optional draft PR without mutating the base checkout.

| Stage | Module | Safety boundary |
| --- | --- | --- |
| Validate plan | [[wiki-research-publisher/src/wiki_research_publisher/validate.py#validate_draft_plan]] | Verbatim quotes, H2 `## ` headings, preclinical/cell/systematic-review scope, multi-line background checks |
| Render page | [[wiki-research-publisher/src/wiki_research_publisher/render.py#apply_draft_plan]] | Exact canonical DOI/PMID/URL footnote reuse, fenced-code tracking, normalized `### ` subsections |
| Draft & publish | [[wiki-research-publisher/src/wiki_research_publisher/pipeline.py#run_publish]] | Diff SHA-256 pinning, open-PR duplicate guard, isolated worktree, `--local-only` orphan-branch cleanup |
| Revise PR | [[wiki-research-publisher/src/wiki_research_publisher/revise.py#revise_pull_request]] | Single `.md` allowlist, trusted reviewer allowlist, packet re-validation, strict git checks |
| Distill rules | [[wiki-research-publisher/src/wiki_research_publisher/distill.py]] | Before/after local student regression gate before `--promote` |

See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/wiki-research-publisher/tree/3d01c1cbb1861a39fd3c1495e6356379b297abf3/docs/diagrams) for visual flows.

## Operating rule

Review destination, duplicate references, and the exact UTF-8 diff before authorizing publication.

- An accepted statement is only one input to page approval; schema validity never proves clinical accuracy.
- Exported rendering and matching helpers in [[wiki-research-publisher/src/wiki_research_publisher/render.py]] are shared directly with `research-dashboard` composition so preview and publish enforce the same rules.

## Verification

Run offline unit and regression checks before changing validation, rendering, or Git worktree logic.

- Run `uv run pytest -v` covering [[wiki-research-publisher/tests/test_pipeline.py]] and [[wiki-research-publisher/tests/test_audit_regressions.py]].
- Verify the draft PR receipt, merge commit, and deployed page independently.

## Explore

Follow a single plan from validation to draft PR or inspect the architecture diagrams.

- [[wiki-research-publisher-operation|Validate a plan and inspect its patch]]
- [[wiki-research-publisher-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at 3d01c1cbb1](https://github.com/wikip-co/wiki-research-publisher/blob/3d01c1cbb1861a39fd3c1495e6356379b297abf3/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
