# Component directory

Follow an entry point at the locked revision. Each gallery describes local commands, behavior and tests. Use [[architecture|system maps]] to trace handoffs.

## scholar-alerts

Track mail separately from the articles it mentions. A repeated alert can point to a paper already in the queue.

Keep human triage when a later message repeats a paper. Filter stored identifiers before applying a sync limit. Commit each small batch before waiting on another mail request.

Compare the number of new message IDs with the number of article records. Replay a duplicate fixture and inspect the previous selection.

[[scholar-alerts/src/scholar_alerts/store.py#AlertStore|Intake entry]] · [Diagrams](https://github.com/wikip-co/scholar-alerts/tree/5ee442d1d5f35afb8ca8996cec8f948565cc8469/docs/diagrams) · [Latest source](https://github.com/wikip-co/scholar-alerts)

[[components/scholar-alerts|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/scholar-alerts/)

## scholar-scraper

Turn a publisher URL into a candidate article with a coverage label and capture method.

An HTTP response can contain a challenge or a preview. Compare the returned title and identifier before accepting the body. Preserve abstract coverage when only the abstract is available.

Compare extracted text with a fixture before changing backend order. A final backend label does not count earlier attempts.

[[scholar-scraper/src/scholar_scraper/pipeline.py#scrape_article|Retrieval entry]] · [Diagrams](https://github.com/wikip-co/scholar-scraper/tree/5720e045003bec1d370ff2c787aebb9806eb66ab/docs/diagrams) · [Latest source](https://github.com/wikip-co/scholar-scraper)

[[components/scholar-scraper|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/scholar-scraper/)

## source-archiver

Bind the capture to an immutable file and check the extracted text against the intended paper.

A matching hash establishes byte identity. Check article identity and usable text separately. Keep a local receipt even when sharing is unavailable.

Run an altered-file fixture and a wrong-title fixture. Public sharing needs a separate decision about rights and access.

[[source-archiver/src/source_archiver/verify.py#verify|Evidence entry]] · [Diagrams](https://github.com/wikip-co/source-archiver/tree/ab688ffc4785d7a1e8e0fd2d7a630c7b56a50a7d/docs/diagrams) · [Latest source](https://github.com/wikip-co/source-archiver)

[[components/source-archiver|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/source-archiver/)

## study-type-classifier

Distinguish study design from the population or biological setting of a result.

Use the design and scope together. A review can describe prior laboratory findings without directly testing them. Preserve uncertainty when evidence conflicts.

Compare the title, abstract and publication type signals. Check whether a change turns a methods description into a finding.

[[study-type-classifier/src/study_type_classifier/classifier.py#classify_study_type|Evidence entry]] · [Diagrams](https://github.com/wikip-co/study-type-classifier/tree/334102c96d0dbaabfab9da4b129f6cd5e80d6081/docs/diagrams) · [Latest source](https://github.com/wikip-co/study-type-classifier)

[[components/study-type-classifier|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/study-type-classifier/)

## markdown-wiki-tools

Index wiki articles and references to identify possible destinations and duplicate citations.

The index follows the content checkout. Refresh it after page changes. A similar name may refer to a derivative or a formulation with different ingredients.

Compare a cached lookup with a fresh parse and inspect the matching reference. Keep ambiguous names for an editor.

[[markdown-wiki-tools/src/markdown_wiki_tools/index.py#load_articles|Placement entry]] · [Diagrams](https://github.com/wikip-co/markdown-wiki-tools/tree/965ab54423664eb8163a4437319c0b5341e4d013/docs/diagrams) · [Latest source](https://github.com/wikip-co/markdown-wiki-tools)

[[components/markdown-wiki-tools|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/markdown-wiki-tools/)

## research-pipeline

Coordinate retrieval, verification, writing and audit for one paper at a time. Private statement extraction has a separate output.

Bind every suggestion to a verified source and a stable range in normalized text. Rank highlights separately from collecting statements. Retain null results and the experimental model.

Compare the same archived input before and after a parser change. A successful quote check cannot establish whether a paraphrase is accurate.

[[research-pipeline/lib/controller.py#Job|Orchestration entry]] · [Diagrams](https://github.com/wikip-co/research-pipeline/tree/d3cc4fc3168303a909c1808743d816a9d732ef9d/docs/diagrams) · [Latest source](https://github.com/wikip-co/research-pipeline)

[[components/research-pipeline|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/research-pipeline/)

## research-dashboard

Present jobs, draft cards and independent statement samples. A saved keep updates private editorial state.

Check the source digest and latest edit version before appending. Export only current keeps. Count all measured intervals including repeated saves and skips.

Inspect the original wording, quotation and surrounding context. Compare evidence JSON with the grouped outline. The running application has no user authentication and belongs on a trusted network.

[[research-dashboard/extracts.py#save|Editorial review entry]] · [Diagrams](https://github.com/wikip-co/research-dashboard/tree/5a9f8e4fc052e18841d8dfbe2a6941d15a0dec90/docs/diagrams) · [Latest source](https://github.com/wikip-co/research-dashboard)

[[components/research-dashboard|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/research-dashboard/)

## wiki-research-publisher

Apply a validated plan to an isolated content checkout and produce a proposed change.

Review destination, duplicate references and the diff before publication. An accepted statement is only one input to page approval.

Compare the base revision and proposed patch. Check the pull request receipt separately from a merged page and its deployment.

[[wiki-research-publisher/src/wiki_research_publisher/pipeline.py#run_publish|Publication entry]] · [Diagrams](https://github.com/wikip-co/wiki-research-publisher/tree/3d01c1cbb1861a39fd3c1495e6356379b297abf3/docs/diagrams) · [Latest source](https://github.com/wikip-co/wiki-research-publisher)

[[components/wiki-research-publisher|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/wiki-research-publisher/)

## cloudinary-uploader

Resolve approved media inputs and public identifiers before uploading optional assets.

Separate media delivery from article capture. Review the input list and public identifiers before sending any file. Keep account configuration outside version control.

Use a test asset and confirm the returned delivery URL. Listing, uploading and deleting are different operations.

[[cloudinary-uploader/src/cloudinary_uploader/client.py#CloudinaryClient|Media entry]] · [Diagrams](https://github.com/wikip-co/cloudinary-uploader/tree/c246b929e43c804bea00e38ef215b2c1df8e303d/docs/diagrams) · [Latest source](https://github.com/wikip-co/cloudinary-uploader)

[[components/cloudinary-uploader|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/cloudinary-uploader/)

## local-inference-setup

Manage local inference profiles, health checks and model services used by the controller.

Inspect installed overrides before profile changes. Record the expected model identity, prior service state and cold start deadline. Preserve the working rollback path.

Verify the expected model after readiness. Distinguish a warm restart from an uncached read and measure device reads separately from wall time.

[[local-inference-setup/scripts/install-systemd.sh|Inference entry]] · [Diagrams](https://github.com/wikip-co/local-inference-setup/tree/6a4ab734378da06c4f52e1787c7e3d7247415f2c/docs/diagrams) · [Latest source](https://github.com/wikip-co/local-inference-setup)

[[components/local-inference-setup|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/local-inference-setup/)

## research-skills

Distribute agent instructions that invoke the independently installed research tools.

Inspect the link target and active tool versions before installation. A skill documents a workflow and cannot grant publication authority.

Check that the resolved skill points into this checkout. Validate each executable separately before submitting a job.

[[research-skills/scripts/install-links.sh|Automation entry]] · [Diagrams](https://github.com/wikip-co/research-skills/tree/d724ad7458633df74c4de0d3369659d864785686/docs/diagrams) · [Latest source](https://github.com/wikip-co/research-skills)

[[components/research-skills|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/research-skills/)

## content

Store encyclopedia pages, references and topic organization independently from generated site files.

A Markdown change on main dispatches a site rebuild. Keep operational guides and experiment material outside the article tree.

Verify the page path, citation and destination branch. Check the downstream deployment before treating a merge as reader-visible.

[Publishing input entry](https://github.com/wikip-co/content/blob/726647a246348e5e66a0becdd626f8a33d2b59d6/.github/workflows/trigger-sites.yml) · [Diagrams](https://github.com/wikip-co/content/tree/726647a246348e5e66a0becdd626f8a33d2b59d6/.github/diagrams) · [Latest source](https://github.com/wikip-co/content)

## wikip.co

Build the website from the content checkout and site templates. Artifact creation and delivery have separate receipts.

The preparation step selects which content reaches the generated site. Keep documentation and repository metadata outside the rendered article tree.

Exercise the preparation boundary test and verify the rendered page against its intended content revision.

[[wikip.co/scripts/prepare-content|Distribution entry]] · [Diagrams](https://github.com/wikip-co/wikip.co/tree/eec5911565403d209b59137e469b3a45251e8fff/docs/diagrams) · [Latest source](https://github.com/wikip-co/wikip.co)

[[components/wikip-co|Integrated guide]] · [Standalone documentation](https://wikip-co.github.io/wikip.co/)
