# Retrieve and identify a paper

The scrape command in [[scholar-scraper/src/scholar_scraper/cli.py]] accepts publisher URLs and local snapshots.

Start debugging with a saved page and the same extraction settings. Trace backend selection in [[scholar-scraper/src/scholar_scraper/pipeline.py#scrape_article]]. A direct response can contain only a preview or a challenge even when its HTTP status indicates success.

[[scholar-scraper/src/scholar_scraper/extract.py]] interprets the page. [[scholar-scraper/src/scholar_scraper/enrich.py]] augments the record. Inspect the final title, DOI, source URL, abstract and body separately. Preserve the backend and the failed attempts when comparing retrieval policies.

## Troubleshooting and verification

Inspect [[scholar-scraper/src/scholar_scraper/validate.py]] before forwarding a result.

A DOI mismatch requires identity review. A missing body can still yield usable abstract coverage. Use registry-abstract with the expected DOI and title to check Crossref and matching Europe PMC records. Never fill missing outcomes from the headline.

If a PDF looks successful, inspect the extracted text for the actual paper. Compare the title and a passage from the source. Forward the source identity to the archiver for independent verification.

See [[scholar-scraper-diagrams|the system views]] and [[scholar-scraper|the component overview]].

[Source at 89f3f30729](https://github.com/wikip-co/scholar-scraper/blob/89f3f30729ac4c5531a870f53db196bc0996c55f/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
