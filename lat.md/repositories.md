# Component directory

Follow an entry point at the locked revision. Each gallery describes local commands, behavior and tests. Use [[architecture|system maps]] to trace handoffs.

## scholar-alerts

Track mail separately from the articles it mentions. A repeated alert can point to a paper already in the queue.

Keep human triage when a later message repeats a paper. Filter stored identifiers before applying a sync limit. Commit each small batch before waiting on another mail request.

Compare the number of new message IDs with the number of article records. Replay a duplicate fixture and inspect the previous selection.

[Intake entry](https://github.com/wikip-co/scholar-alerts/blob/2404ec0f936ae9863f373b8f213dc710a64f4815/src/scholar_alerts/store.py) · [Diagrams](https://github.com/wikip-co/scholar-alerts/tree/2404ec0f936ae9863f373b8f213dc710a64f4815/docs/diagrams) · [Latest source](https://github.com/wikip-co/scholar-alerts)

## scholar-scraper

Turn a publisher URL into a candidate article with a coverage label and capture method.

An HTTP response can contain a challenge or a preview. Compare the returned title and identifier before accepting the body. Preserve abstract coverage when only the abstract is available.

Compare extracted text with a fixture before changing backend order. A final backend label does not count earlier attempts.

[Retrieval entry](https://github.com/wikip-co/scholar-scraper/blob/ee7583d823b58df278ce3af07fd83a230c715f53/src/scholar_scraper/pipeline.py) · [Diagrams](https://github.com/wikip-co/scholar-scraper/tree/ee7583d823b58df278ce3af07fd83a230c715f53/docs/diagrams) · [Latest source](https://github.com/wikip-co/scholar-scraper)

## source-archiver

Bind the capture to an immutable file and check the extracted text against the intended paper.

A matching hash establishes byte identity. Check article identity and usable text separately. Keep a local receipt even when sharing is unavailable.

Run an altered-file fixture and a wrong-title fixture. Public sharing needs a separate decision about rights and access.

[Evidence entry](https://github.com/wikip-co/source-archiver/blob/123c2e0b9294e98559dd811685b2a10350b0f090/src/source_archiver/verify.py) · [Diagrams](https://github.com/wikip-co/source-archiver/tree/123c2e0b9294e98559dd811685b2a10350b0f090/docs/diagrams) · [Latest source](https://github.com/wikip-co/source-archiver)

## study-type-classifier

Distinguish study design from the population or biological setting of a result.

Use the design and scope together. A review can describe prior laboratory findings without directly testing them. Preserve uncertainty when evidence conflicts.

Compare the title, abstract and publication type signals. Check whether a change turns a methods description into a finding.

[Evidence entry](https://github.com/wikip-co/study-type-classifier/blob/1d8af9140c7beb7b2b09129038c4d437ee73a25f/src/study_type_classifier/classifier.py) · [Diagrams](https://github.com/wikip-co/study-type-classifier/tree/1d8af9140c7beb7b2b09129038c4d437ee73a25f/docs/diagrams) · [Latest source](https://github.com/wikip-co/study-type-classifier)

## markdown-wiki-tools

Index wiki articles and references to identify possible destinations and duplicate citations.

The index follows the content checkout. Refresh it after page changes. A similar name may refer to a derivative or a formulation with different ingredients.

Compare a cached lookup with a fresh parse and inspect the matching reference. Keep ambiguous names for an editor.

[Placement entry](https://github.com/wikip-co/markdown-wiki-tools/blob/e5f4fac376e8baef33d9c4d921d6ee9263e02532/src/markdown_wiki_tools/index.py) · [Diagrams](https://github.com/wikip-co/markdown-wiki-tools/tree/e5f4fac376e8baef33d9c4d921d6ee9263e02532/docs/diagrams) · [Latest source](https://github.com/wikip-co/markdown-wiki-tools)

## research-pipeline

Coordinate retrieval, verification, writing and audit for one paper at a time. Private statement extraction has a separate output.

Bind every suggestion to a verified source and a stable range in normalized text. Rank highlights separately from collecting statements. Retain null results and the experimental model.

Compare the same archived input before and after a parser change. A successful quote check cannot establish whether a paraphrase is accurate.

[Orchestration entry](https://github.com/wikip-co/research-pipeline/blob/1a98a69b4ce13fc8c5a68d2a61bca6834339516e/lib/controller.py) · [Diagrams](https://github.com/wikip-co/research-pipeline/tree/1a98a69b4ce13fc8c5a68d2a61bca6834339516e/docs/diagrams) · [Latest source](https://github.com/wikip-co/research-pipeline)

## research-dashboard

Present jobs, draft cards and independent statement samples. A saved keep updates private editorial state.

Check the source digest and latest edit version before appending. Export only current keeps. Count all measured intervals including repeated saves and skips.

Inspect the original wording, quotation and surrounding context. Compare evidence JSON with the grouped outline. The running application has no user authentication and belongs on a trusted network.

[Editorial review entry](https://github.com/wikip-co/research-dashboard/blob/dbe97e10ea1a25ed2f17a74db099f8fbe374b6eb/extracts.py) · [Diagrams](https://github.com/wikip-co/research-dashboard/tree/dbe97e10ea1a25ed2f17a74db099f8fbe374b6eb/docs/diagrams) · [Latest source](https://github.com/wikip-co/research-dashboard)

## wiki-research-publisher

Apply a validated plan to an isolated content checkout and produce a proposed change.

Review destination, duplicate references and the diff before publication. An accepted statement is only one input to page approval.

Compare the base revision and proposed patch. Check the pull request receipt separately from a merged page and its deployment.

[Publication entry](https://github.com/wikip-co/wiki-research-publisher/blob/c9a117afd8a7190c17ad6d269e787a0dea07b830/src/wiki_research_publisher/pipeline.py) · [Diagrams](https://github.com/wikip-co/wiki-research-publisher/tree/c9a117afd8a7190c17ad6d269e787a0dea07b830/docs/diagrams) · [Latest source](https://github.com/wikip-co/wiki-research-publisher)

## cloudinary-uploader

Resolve approved media inputs and public identifiers before uploading optional assets.

Separate media delivery from article capture. Review the input list and public identifiers before sending any file. Keep account configuration outside version control.

Use a test asset and confirm the returned delivery URL. Listing, uploading and deleting are different operations.

[Media entry](https://github.com/wikip-co/cloudinary-uploader/blob/b0fc405036e98c431ac12229b39e5da826400a77/src/cloudinary_uploader/client.py) · [Diagrams](https://github.com/wikip-co/cloudinary-uploader/tree/b0fc405036e98c431ac12229b39e5da826400a77/docs/diagrams) · [Latest source](https://github.com/wikip-co/cloudinary-uploader)

## local-inference-setup

Manage local inference profiles, health checks and model services used by the controller.

Inspect installed overrides before profile changes. Record the expected model identity, prior service state and cold start deadline. Preserve the working rollback path.

Verify the expected model after readiness. Distinguish a warm restart from an uncached read and measure device reads separately from wall time.

[Inference entry](https://github.com/wikip-co/local-inference-setup/blob/600474d0e7cb373ca88f28daacc67f9e6a1f14f8/scripts/install-systemd.sh) · [Diagrams](https://github.com/wikip-co/local-inference-setup/tree/600474d0e7cb373ca88f28daacc67f9e6a1f14f8/docs/diagrams) · [Latest source](https://github.com/wikip-co/local-inference-setup)

## research-skills

Distribute agent instructions that invoke the independently installed research tools.

Inspect the link target and active tool versions before installation. A skill documents a workflow and cannot grant publication authority.

Check that the resolved skill points into this checkout. Validate each executable separately before submitting a job.

[Automation entry](https://github.com/wikip-co/research-skills/blob/e828b46732c69e10830903425cfc9604cc0e73fc/scripts/install-links.sh) · [Diagrams](https://github.com/wikip-co/research-skills/tree/e828b46732c69e10830903425cfc9604cc0e73fc/docs/diagrams) · [Latest source](https://github.com/wikip-co/research-skills)

## content

Store encyclopedia pages, references and topic organization independently from generated site files.

A Markdown change on main dispatches a site rebuild. Keep operational guides and experiment material outside the article tree.

Verify the page path, citation and destination branch. Check the downstream deployment before treating a merge as reader-visible.

[Publishing input entry](https://github.com/wikip-co/content/blob/7fb8b2f4c35a7a24f1c8620107a6b446ac00d886/.github/workflows/trigger-sites.yml) · [Diagrams](https://github.com/wikip-co/content/tree/7fb8b2f4c35a7a24f1c8620107a6b446ac00d886/.github/diagrams) · [Latest source](https://github.com/wikip-co/content)

## wikip.co

Build the website from the content checkout and site templates. Artifact creation and delivery have separate receipts.

The preparation step selects which content reaches the generated site. Keep documentation and repository metadata outside the rendered article tree.

Exercise the preparation boundary test and verify the rendered page against its intended content revision.

[Distribution entry](https://github.com/wikip-co/wikip.co/blob/2b7bf160d927d49b3a34d5ca8f5be07e22359eba/scripts/prepare-content) · [Diagrams](https://github.com/wikip-co/wikip.co/tree/2b7bf160d927d49b3a34d5ca8f5be07e22359eba/docs/diagrams) · [Latest source](https://github.com/wikip-co/wikip.co)
