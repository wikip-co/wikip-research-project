# Retrieve and identify a paper

Start in [[scholar-scraper/src/scholar_scraper/cli.py]] to run `scrape`, `registry-abstract`, `canonicalize`, or `backends` against URLs or local snapshots.

- **Normalize & guard**: [[scholar-scraper/src/scholar_scraper/urls.py]] rewrites publisher PDF gates with exact/suffix host matching (`_host_matches`); [[scholar-scraper/src/scholar_scraper/url_safety.py#validate_public_url]] blocks private, loopback, link-local, or credentialed URLs.
- **Fetch**: [[scholar-scraper/src/scholar_scraper/pipeline.py#scrape_article]] walks the backend ladder. [[scholar-scraper/src/scholar_scraper/backends/http.py#HttpBackend]] validates every `curl_cffi` redirect hop manually (`allow_redirects=False`, max 10 hops), enforces a 25 MiB cap, and preserves `raw_bytes` for PDF responses so `scrape_article` parses them directly without a stdlib re-download. Browser adapters enforce async Playwright or `page.route` SSRF guards.
- **Extract**: [[scholar-scraper/src/scholar_scraper/extract.py]] scores all deduplicated `CONTENT_SELECTORS` candidates to pick the best body container, skips script/style/svg text for `publication_date`, and wraps PDF parse errors in `ExtractionError`.
- **Enrich**: [[scholar-scraper/src/scholar_scraper/enrich.py]] strips attribute-less JATS inline tags in `plain_title()`, rejects Crossref/PubMed DOI or title mismatches, and retains validated Europe PMC `pmcid` in `registry-abstract`.

## Troubleshooting and verification

Inspect [[scholar-scraper/src/scholar_scraper/validate.py]] and the `attempts` list before forwarding a scraped article downstream.

- **False CAPTCHA flags**: `detect_extraction_issues` strips `<head>`/`<script>`/`<style>`/`<noscript>` and skips `captcha_page` when a substantial valid body exists; if a real interstitial slips through, inspect `raw_sample` and title validity first.
- **DOI or title mismatch**: Never merge conflicting Crossref or PubMed records; use `registry-abstract` with expected DOI and title when only abstract coverage is available.
- **PDF checks**: Verify extracted text contains the actual paper title and body passages, then forward source identity to the archiver for independent verification.
- **Offline repro**: Re-run `scrape` with `--html-file` or a local PDF and `--no-enrich` to isolate extraction from network variability.

See [[scholar-scraper-diagrams|the system views]] and [[scholar-scraper|the component overview]].

[Source at 5720e04500](https://github.com/wikip-co/scholar-scraper/blob/5720e045003bec1d370ff2c787aebb9806eb66ab/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
