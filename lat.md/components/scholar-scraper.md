# scholar-scraper

Turn a publisher URL into a candidate article with a coverage label and capture method.

## Operating rule

An HTTP response can contain a challenge or a preview. Compare the returned title and identifier before accepting the body. Preserve abstract coverage when only the abstract is available.

Start at [[scholar-scraper/src/scholar_scraper/pipeline.py#scrape_article]]. See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/scholar-scraper/tree/73ca3416ee3d94e6b26593ffd76b6b31d3cddf47/docs/diagrams) for the local flow.

## Verification

Compare extracted text with a fixture before changing backend order. A final backend label does not count earlier attempts.

Follow [[scholar-scraper/tests/test_pipeline.py]] for the corresponding check or workflow.

## Explore

Trace one operation across the commands and the component diagrams.

- [[scholar-scraper-operation|Retrieve and identify a paper]]
- [[scholar-scraper-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at 73ca3416ee](https://github.com/wikip-co/scholar-scraper/blob/73ca3416ee3d94e6b26593ffd76b6b31d3cddf47/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
