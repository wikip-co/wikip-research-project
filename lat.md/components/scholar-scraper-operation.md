# Retrieve and identify a paper

The scrape command in [src/scholar_scraper/cli.py](https://github.com/wikip-co/scholar-scraper/blob/8ab06a50d72c7ff8cb39fc74b95b6ddd3236e6bf/src/scholar_scraper/cli.py) accepts publisher URLs and local snapshots.

Start debugging with a saved page and the same extraction settings. Trace backend selection in [src/scholar_scraper/pipeline.py#scrape_article](https://github.com/wikip-co/scholar-scraper/blob/8ab06a50d72c7ff8cb39fc74b95b6ddd3236e6bf/src/scholar_scraper/pipeline.py#L84). A direct response can contain only a preview or a challenge even when its HTTP status indicates success.

[src/scholar_scraper/extract.py](https://github.com/wikip-co/scholar-scraper/blob/8ab06a50d72c7ff8cb39fc74b95b6ddd3236e6bf/src/scholar_scraper/extract.py) interprets the page. [src/scholar_scraper/enrich.py](https://github.com/wikip-co/scholar-scraper/blob/8ab06a50d72c7ff8cb39fc74b95b6ddd3236e6bf/src/scholar_scraper/enrich.py) augments the record. Inspect the final title, DOI, source URL, abstract and body separately. Preserve the backend and the failed attempts when comparing retrieval policies.

## Troubleshooting and verification

Inspect [src/scholar_scraper/validate.py](https://github.com/wikip-co/scholar-scraper/blob/8ab06a50d72c7ff8cb39fc74b95b6ddd3236e6bf/src/scholar_scraper/validate.py) before forwarding a result.

A DOI mismatch requires identity review. A missing body can still yield usable abstract coverage. Use registry-abstract with the expected DOI and title to check Crossref and matching Europe PMC records. Never fill missing outcomes from the headline.

If a PDF looks successful, inspect the extracted text for the actual paper. Compare the title and a passage from the source. Forward the source identity to the archiver for independent verification.

See [[scholar-scraper-diagrams|the system views]] and [[scholar-scraper|the component overview]].

[Source at 8ab06a50d7](https://github.com/wikip-co/scholar-scraper/blob/8ab06a50d72c7ff8cb39fc74b95b6ddd3236e6bf/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
