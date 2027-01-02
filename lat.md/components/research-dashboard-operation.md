# Start a private review desk

Use a sibling research-pipeline checkout and Python 3.13 or newer.

Run `uv sync --frozen` in this repository to prepare the environment. Inspect [[research-dashboard/launch]] before running it. It sources the trusted shell file selected by RESEARCH_PIPELINE_ENV, normally `$HOME/.config/research-pipeline.env`, then uses the local virtual environment. The optional user service can supply additional settings.

Set DASH_STATE to a private directory for a disposable desk. Configure SCHOLAR_ALERTS_DB for the existing intake queue. Configure RESEARCH_WIKI_REPO and the required policy and skill files before attempting draft jobs. Check the seven CLI tools separately. The public clone does not supply a private policy or credentials.

Review [[research-dashboard/serve.py]] and [[research-dashboard/app.py]] first. The default is loopback on port 8765. DASH_LAN also binds a configured private IPv4 address with a /24 or narrower subnet. Anyone with access can read and operate the desk. [[research-dashboard/app.py#lifespan]] initializes state and starts a worker. Avoid a second worker on the same database.

## Troubleshooting and verification

Start with a completed private sample through [[research-dashboard/samples.py#register]].

A sample has a separate identity from a draft card. Inspect [[research-dashboard/extracts.py#save]] for edit validation and [[research-dashboard/store.py]] for the append-only history. Reload after a version conflict. A retry with an old version must fail.

An export includes the latest keeps and their evidence. The original quotations remain private. Inspect [[research-dashboard/placement.py]] for ambiguous subjects and [[research-dashboard/jobs.py]] for queued or interrupted work. A saved statement, a reviewed article and a published page are three separate events.

See [[research-dashboard-diagrams|the system views]] and [[research-dashboard|the component overview]].

## Masked comparisons

Use [[research-dashboard/trials.py#schedule]] to install a local comparison after preparing the paired trial and kept outlines in the pipeline. The public documentation build never sees the private packets.

From this checkout run `.venv/bin/python trials.py --install "$RATINGS" "$MIRROR/outlines.json"` under the same DASH_STATE as the running desk. The installer refuses an existing comparisons directory. Keep raw evidence private. In Review, open Editorial trial. The queue reuses ratings for identical lists. Order varies across papers, and method names are hidden. Layout remains visible.

Check each statement against its source. The [[research-dashboard/static/comparisons.js#clock|screen timer]] measures editorial effort. It counts up from zero and pauses when the tab is hidden or you select Pause. Use Resume to continue. If the tab stays visible during a break, that time counts too. Save before leaving. The desk stores one completed rating per screen in a separate database. Unsaved time and offline work are excluded. Once all screens are complete, run `.venv/bin/python trials.py` to compare seconds, unchanged keeps, edits and flags. [[research-dashboard/trials.py#report]] divides unchanged keeps by active hours for each method. There is no speed target. Shared ratings count toward each matching method. Never add their times across methods to estimate total effort.

## New article comparison

Open Selected batch and select Extract private statements only to choose the reading order.

Use current highlights, the abstract position rule, Clef, a combined list or coverage across sections. An optional limit applies separately to each ranking. The combined list can use up to twice that limit. Clef and combined ranking require the local decision service for startup. Read any fallback notice above the statements. Standalone cleanup and structured abstract matching are independent experiments. Inspect earlier wording and quotations before keeping an edit.

For a prepared single-exposure comparison use `.venv/bin/python trials.py --round replication --install "$RATINGS" "$RATINGS/outlines.json"`. Open Review → New articles. The replication has its own queue and results database. The earlier pilot stays available. Each selected paper appears once. Judge the statements, check the evidence and mark missing findings or lost qualifications. Save before switching devices.

The optional idle setting pauses after two minutes without interaction. Resume explicitly. Check the interruption box if a break affected your review. Focus in a correction field counts as editing. An open source panel otherwise counts as source checking. The rest counts as reading and rating. These are interface estimates. The clock measures active seconds, while wall time includes pauses.

After completion run `.venv/bin/python trials.py --round replication --effort`. [[research-dashboard/trials.py#effort]] counts each screen once overall, reports median and nearest-rank 90th percentile durations, and flags intervals over five minutes without deleting them. Older records lack phase timing. Use the separate article review metrics for actual draft acceptances. Trial ratings never approve a contribution.

## Where statements belong

Open Subject, headings and attribution. Subject proposes the natural item page. The desk checks titles, aliases and filenames. Confirm any unmatched or ambiguous destination before placing the statement.

Topic is the most specific heading. Enter up to three parent headings from broad to narrow. Reuse a path saved for the same subject in the current review, select an existing page section, or choose a source suggestion when offered. Clear all parents to return to a flat heading. The path above the statement previews your choices.

For example, place a laboratory observation under Nerve damage → Oxygen deprivation → Cell signaling. Retain the actual experimental model in the statement. The editor must check that the source supports the broader headings.

Use Keep to include a statement in the private Markdown outline and evidence JSON. [[research-dashboard/extracts.py#markdown]] renders shared headings once per branch. [[research-dashboard/extracts.py#save]] records a new version. An older client omitting the path preserves it. Neither action edits a public article.

## Reviewing across papers

Open Review → Results for the completed independent comparison. [[research-dashboard/trials.py#summary]] shows unchanged keeps, edits, skips and active time only after all screens are saved.

Divide unchanged keeps by active hours to compare inspection effort. Different papers and long screens can dominate small groups.

For new section batches, Balanced reserves places for findings, qualifications and background. It requests Clef and defaults to four highlights. The extra abstract pass includes structured matching and can add up to three source sentences. Both options start off. Inspect recovered suggestions, possible null results and limitations using the filters. Check uncovered passages even if no suggestion mentions them.

In Subject, headings and attribution, reuse earlier parent paths for the same subject across papers. [[research-dashboard/placement.py#resolve]] offers possible related pages. Selecting a destination override preserves the exact substance. Only a saved selection changes placement. Clear it for automatic matching. A missing saved page needs another decision.

Open Review → Article preview. [[research-dashboard/composition.py#preview]] verifies a read-only snapshot of the desk. [[research-dashboard/static/composition.js#articlePreview]] groups the latest keeps by destination, or by subject if unmatched. Compare current Markdown with proposed additions. Inspect repeated wording and possible differences under a shared heading. Follow Review statement to check a source or revise its placement.

The preview retains a separate source number for each DOI within a group. Abstract-only evidence and cited background need appropriate qualification. A comparison rating never enters the preview. No public page or alert changes here.

[Source at 6e0cd99da7](https://github.com/wikip-co/research-dashboard/blob/6e0cd99da7f7778ba117bbf934284b174c1f2b37/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
