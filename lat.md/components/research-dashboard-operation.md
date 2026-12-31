# Start a private review desk

Use a sibling research-pipeline checkout and Python 3.13 or newer.

Run `uv sync --frozen` in this repository to prepare the environment. Inspect [launch](https://github.com/wikip-co/research-dashboard/blob/82f2e1df83a14947bba469a742ed65bf02bb25f0/launch) before running it. It sources the trusted shell file selected by RESEARCH_PIPELINE_ENV, normally `$HOME/.config/research-pipeline.env`, then uses the local virtual environment. The optional user service can supply additional settings.

Set DASH_STATE to a private directory for a disposable desk. Configure SCHOLAR_ALERTS_DB for the existing intake queue. Configure RESEARCH_WIKI_REPO and the required policy and skill files before attempting draft jobs. Check the seven CLI tools separately. The public clone does not supply a private policy or credentials.

Review [serve.py](https://github.com/wikip-co/research-dashboard/blob/82f2e1df83a14947bba469a742ed65bf02bb25f0/serve.py) and [app.py](https://github.com/wikip-co/research-dashboard/blob/82f2e1df83a14947bba469a742ed65bf02bb25f0/app.py) first. The default is loopback on port 8765. DASH_LAN also binds a configured private IPv4 address with a /24 or narrower subnet. Anyone with access can read and operate the desk. Starting the application initializes state and starts a worker. Avoid a second worker on the same database.

## Troubleshooting and verification

Start with a completed private sample through [samples.py#register](https://github.com/wikip-co/research-dashboard/blob/82f2e1df83a14947bba469a742ed65bf02bb25f0/samples.py#L49).

A sample has a separate identity from a draft card. Inspect [extracts.py#save](https://github.com/wikip-co/research-dashboard/blob/82f2e1df83a14947bba469a742ed65bf02bb25f0/extracts.py#L141) for edit validation and [store.py](https://github.com/wikip-co/research-dashboard/blob/82f2e1df83a14947bba469a742ed65bf02bb25f0/store.py) for the append-only history. Reload after a version conflict. A retry with an old version must fail.

An export includes the latest keeps and their evidence. The original quotations remain private. Inspect [placement.py](https://github.com/wikip-co/research-dashboard/blob/82f2e1df83a14947bba469a742ed65bf02bb25f0/placement.py) for ambiguous subjects and [jobs.py](https://github.com/wikip-co/research-dashboard/blob/82f2e1df83a14947bba469a742ed65bf02bb25f0/jobs.py) for queued or interrupted work. A saved statement, a reviewed article and a published page are three separate events.

See [[research-dashboard-diagrams|the system views]] and [[research-dashboard|the component overview]].

## Masked comparisons

Use [trials.py#schedule](https://github.com/wikip-co/research-dashboard/blob/82f2e1df83a14947bba469a742ed65bf02bb25f0/trials.py#L22) to install a local comparison after preparing the paired trial and kept outlines in the pipeline. The public documentation build never sees the private packets.

From this checkout run `.venv/bin/python trials.py --install "$RATINGS" "$MIRROR/outlines.json"` under the same DASH_STATE as the running desk. The installer refuses an existing comparisons directory. Keep raw evidence private. In Review, open Editorial trial. The queue reuses ratings for identical lists. Order varies across papers, and method names are hidden. Layout remains visible.

Check each statement against its source. The clock pauses when the page is hidden or paused manually. Save before leaving. The desk stores one completed rating per screen in a separate database. Unsaved time and offline work are excluded. Once all screens are complete, run `.venv/bin/python trials.py` to compare seconds, unchanged keeps, edits and flags. Shared ratings count toward each matching method. Never add their times across methods to estimate total effort.

[Source at 82f2e1df83](https://github.com/wikip-co/research-dashboard/blob/82f2e1df83a14947bba469a742ed65bf02bb25f0/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
