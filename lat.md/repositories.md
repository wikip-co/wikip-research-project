# Component directory

Follow an entry point at the locked revision. Each gallery describes local commands, behavior and tests. Use [[architecture|system maps]] to trace handoffs.

## scholar-alerts

Track mail separately from the articles it mentions. A repeated alert can point to a paper already in the queue.

Keep human triage when a later message repeats a paper. Filter stored identifiers before applying a sync limit. Commit each small batch before waiting on another mail request.

Compare the number of new message IDs with the number of article records. Replay a duplicate fixture and inspect the previous selection.

[Intake entry](https://github.com/wikip-co/scholar-alerts/blob/0d02216e953bfb94dcda714750b706c7477aa42b/src/scholar_alerts/store.py) · [Diagrams](https://github.com/wikip-co/scholar-alerts/tree/0d02216e953bfb94dcda714750b706c7477aa42b/docs/diagrams) · [Latest source](https://github.com/wikip-co/scholar-alerts)

[[components/scholar-alerts|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/scholar-alerts/)

## scholar-scraper

Turn a publisher URL into a candidate article with a coverage label and capture method.

An HTTP response can contain a challenge or a preview. Compare the returned title and identifier before accepting the body. Preserve abstract coverage when only the abstract is available.

Compare extracted text with a fixture before changing backend order. A final backend label does not count earlier attempts.

[Retrieval entry](https://github.com/wikip-co/scholar-scraper/blob/8ab06a50d72c7ff8cb39fc74b95b6ddd3236e6bf/src/scholar_scraper/pipeline.py) · [Diagrams](https://github.com/wikip-co/scholar-scraper/tree/8ab06a50d72c7ff8cb39fc74b95b6ddd3236e6bf/docs/diagrams) · [Latest source](https://github.com/wikip-co/scholar-scraper)

[[components/scholar-scraper|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/scholar-scraper/)

## source-archiver

Bind the capture to an immutable file and check the extracted text against the intended paper.

A matching hash establishes byte identity. Check article identity and usable text separately. Keep a local receipt even when sharing is unavailable.

Run an altered-file fixture and a wrong-title fixture. Public sharing needs a separate decision about rights and access.

[Evidence entry](https://github.com/wikip-co/source-archiver/blob/3a9c4b3c511d80c8f6175f48f627df3bbdb602d6/src/source_archiver/verify.py) · [Diagrams](https://github.com/wikip-co/source-archiver/tree/3a9c4b3c511d80c8f6175f48f627df3bbdb602d6/docs/diagrams) · [Latest source](https://github.com/wikip-co/source-archiver)

[[components/source-archiver|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/source-archiver/)

## study-type-classifier

Distinguish study design from the population or biological setting of a result.

Use the design and scope together. A review can describe prior laboratory findings without directly testing them. Preserve uncertainty when evidence conflicts.

Compare the title, abstract and publication type signals. Check whether a change turns a methods description into a finding.

[Evidence entry](https://github.com/wikip-co/study-type-classifier/blob/168fc092e2aad2290f6628030c9d1ab4c6126ba8/src/study_type_classifier/classifier.py) · [Diagrams](https://github.com/wikip-co/study-type-classifier/tree/168fc092e2aad2290f6628030c9d1ab4c6126ba8/docs/diagrams) · [Latest source](https://github.com/wikip-co/study-type-classifier)

[[components/study-type-classifier|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/study-type-classifier/)

## markdown-wiki-tools

Index wiki articles and references to identify possible destinations and duplicate citations.

The index follows the content checkout. Refresh it after page changes. A similar name may refer to a derivative or a formulation with different ingredients.

Compare a cached lookup with a fresh parse and inspect the matching reference. Keep ambiguous names for an editor.

[Placement entry](https://github.com/wikip-co/markdown-wiki-tools/blob/5ab0be5e9971a36dad2b4f80bc24dae5a52bc398/src/markdown_wiki_tools/index.py) · [Diagrams](https://github.com/wikip-co/markdown-wiki-tools/tree/5ab0be5e9971a36dad2b4f80bc24dae5a52bc398/docs/diagrams) · [Latest source](https://github.com/wikip-co/markdown-wiki-tools)

[[components/markdown-wiki-tools|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/markdown-wiki-tools/)

## research-pipeline

Coordinate retrieval, verification, writing and audit for one paper at a time. Private statement extraction has a separate output.

Bind every suggestion to a verified source and a stable range in normalized text. Rank highlights separately from collecting statements. Retain null results and the experimental model.

Compare the same archived input before and after a parser change. A successful quote check cannot establish whether a paraphrase is accurate.

[Orchestration entry](https://github.com/wikip-co/research-pipeline/blob/1f687782728abaa5e2c1034110fd11cd55665b46/lib/controller.py) · [Diagrams](https://github.com/wikip-co/research-pipeline/tree/1f687782728abaa5e2c1034110fd11cd55665b46/docs/diagrams) · [Latest source](https://github.com/wikip-co/research-pipeline)

[[components/research-pipeline|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/research-pipeline/)

## research-dashboard

Present jobs, draft cards and independent statement samples. A saved keep updates private editorial state.

Check the source digest and latest edit version before appending. Export only current keeps. Count all measured intervals including repeated saves and skips.

Inspect the original wording, quotation and surrounding context. Compare evidence JSON with the grouped outline. The running application has no user authentication and belongs on a trusted network.

[Editorial review entry](https://github.com/wikip-co/research-dashboard/blob/82f2e1df83a14947bba469a742ed65bf02bb25f0/extracts.py) · [Diagrams](https://github.com/wikip-co/research-dashboard/tree/82f2e1df83a14947bba469a742ed65bf02bb25f0/docs/diagrams) · [Latest source](https://github.com/wikip-co/research-dashboard)

[[components/research-dashboard|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/research-dashboard/)

## wiki-research-publisher

Apply a validated plan to an isolated content checkout and produce a proposed change.

Review destination, duplicate references and the diff before publication. An accepted statement is only one input to page approval.

Compare the base revision and proposed patch. Check the pull request receipt separately from a merged page and its deployment.

[Publication entry](https://github.com/wikip-co/wiki-research-publisher/blob/0c822f8f9132d0e1730ec5442c4efb73724074d6/src/wiki_research_publisher/pipeline.py) · [Diagrams](https://github.com/wikip-co/wiki-research-publisher/tree/0c822f8f9132d0e1730ec5442c4efb73724074d6/docs/diagrams) · [Latest source](https://github.com/wikip-co/wiki-research-publisher)

[[components/wiki-research-publisher|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/wiki-research-publisher/)

## cloudinary-uploader

Resolve approved media inputs and public identifiers before uploading optional assets.

Separate media delivery from article capture. Review the input list and public identifiers before sending any file. Keep account configuration outside version control.

Use a test asset and confirm the returned delivery URL. Listing, uploading and deleting are different operations.

[Media entry](https://github.com/wikip-co/cloudinary-uploader/blob/d265091feee8fada29f18bd9ce86701ce9647158/src/cloudinary_uploader/client.py) · [Diagrams](https://github.com/wikip-co/cloudinary-uploader/tree/d265091feee8fada29f18bd9ce86701ce9647158/docs/diagrams) · [Latest source](https://github.com/wikip-co/cloudinary-uploader)

[[components/cloudinary-uploader|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/cloudinary-uploader/)

## local-inference-setup

Manage local inference profiles, health checks and model services used by the controller.

Inspect installed overrides before profile changes. Record the expected model identity, prior service state and cold start deadline. Preserve the working rollback path.

Verify the expected model after readiness. Distinguish a warm restart from an uncached read and measure device reads separately from wall time.

[Inference entry](https://github.com/wikip-co/local-inference-setup/blob/21c27dc837961eda7db8297f6d92f6f9746f83af/scripts/install-systemd.sh) · [Diagrams](https://github.com/wikip-co/local-inference-setup/tree/21c27dc837961eda7db8297f6d92f6f9746f83af/docs/diagrams) · [Latest source](https://github.com/wikip-co/local-inference-setup)

[[components/local-inference-setup|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/local-inference-setup/)

## research-skills

Distribute agent instructions that invoke the independently installed research tools.

Inspect the link target and active tool versions before installation. A skill documents a workflow and cannot grant publication authority.

Check that the resolved skill points into this checkout. Validate each executable separately before submitting a job.

[Automation entry](https://github.com/wikip-co/research-skills/blob/d555d85f60fc0154e5b2105c65975a09ae150fbb/scripts/install-links.sh) · [Diagrams](https://github.com/wikip-co/research-skills/tree/d555d85f60fc0154e5b2105c65975a09ae150fbb/docs/diagrams) · [Latest source](https://github.com/wikip-co/research-skills)

[[components/research-skills|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/research-skills/)

## content

Store encyclopedia pages, references and topic organization independently from generated site files.

A Markdown change on main dispatches a site rebuild. Keep operational guides and experiment material outside the article tree.

Verify the page path, citation and destination branch. Check the downstream deployment before treating a merge as reader-visible.

[Publishing input entry](https://github.com/wikip-co/content/blob/7fb8b2f4c35a7a24f1c8620107a6b446ac00d886/.github/workflows/trigger-sites.yml) · [Diagrams](https://github.com/wikip-co/content/tree/7fb8b2f4c35a7a24f1c8620107a6b446ac00d886/.github/diagrams) · [Latest source](https://github.com/wikip-co/content)

## wikip.co

Build the website from the content checkout and site templates. Artifact creation and delivery have separate receipts.

The preparation step selects which content reaches the generated site. Keep documentation and repository metadata outside the rendered article tree.

Exercise the preparation boundary test and verify the rendered page against its intended content revision.

[Distribution entry](https://github.com/wikip-co/wikip.co/blob/7e10d9491a9f47097c8bc42ed57cbb05c6d71d8a/scripts/prepare-content) · [Diagrams](https://github.com/wikip-co/wikip.co/tree/7e10d9491a9f47097c8bc42ed57cbb05c6d71d8a/docs/diagrams) · [Latest source](https://github.com/wikip-co/wikip.co)

[[components/wikip-co|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/wikip.co/)
