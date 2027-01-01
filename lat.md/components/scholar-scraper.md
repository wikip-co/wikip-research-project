# scholar-scraper

Turn a publisher URL into a candidate article with a coverage label and capture method.

## Operating rule

An HTTP response can contain a challenge or a preview. Compare the returned title and identifier before accepting the body. Preserve abstract coverage when only the abstract is available.

Start at [[scholar-scraper/src/scholar_scraper/pipeline.py#scrape_article]]. See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/scholar-scraper/tree/89f3f30729ac4c5531a870f53db196bc0996c55f/docs/diagrams) for the local flow.

## Verification

Compare extracted text with a fixture before changing backend order. A final backend label does not count earlier attempts.

Follow [[scholar-scraper/tests/test_pipeline.py]] for the corresponding check or workflow.

## Explore

Trace one operation across the commands and the component diagrams.

- [[scholar-scraper-operation|Retrieve and identify a paper]]
- [[scholar-scraper-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at 89f3f30729](https://github.com/wikip-co/scholar-scraper/blob/89f3f30729ac4c5531a870f53db196bc0996c55f/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
