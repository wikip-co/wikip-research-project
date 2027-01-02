# scholar-scraper

Turn a publisher URL, local HTML/PDF file, or known DOI into a validated article record with explicit coverage and retrieval diagnostics.

## Operating rule

Validate targets before every network hop, select the best article container or preserved raw PDF bytes, and verify title and DOI before accepting content.

- Start at [[scholar-scraper/src/scholar_scraper/pipeline.py#scrape_article]] for backend orchestration and raw PDF handling.
- Check [[scholar-scraper/src/scholar_scraper/url_safety.py#validate_public_url]] and [[scholar-scraper/src/scholar_scraper/backends/http.py#HttpBackend]] for SSRF and payload-size boundaries.
- See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/scholar-scraper/tree/5720e045003bec1d370ff2c787aebb9806eb66ab/docs/diagrams) for local views.

## Safety stops and invariants

Enforce network isolation, extraction accuracy, and registry identity guards before returning a result.

- **Per-hop & route SSRF guards**: `HttpBackend` disables automatic `curl_cffi` redirects (`allow_redirects=False`), validates every redirect hop via `validate_public_url()`, and caps responses at 25 MiB; `BrowserUseBackend` uses `make_async_playwright_route_guard()` and `BrowseBackend` installs an in-page `page.route` guard.
- **Exact/suffix host matching**: Publisher rewrites, DOI extraction, and PDF-URL detection in [[scholar-scraper/src/scholar_scraper/urls.py]] match exact hosts or subdomains only (`_host_matches`).
- **Raw PDF retention**: When `HttpBackend` receives a PDF response, `scrape_article` parses `FetchResult.raw_bytes` directly instead of downgrading to a second stdlib download.
- **Best container & body-gated challenge checks**: [[scholar-scraper/src/scholar_scraper/extract.py]] scores every deduplicated `CONTENT_SELECTORS` candidate; [[scholar-scraper/src/scholar_scraper/validate.py]] strips `<head>`/`<script>` tags for `captcha_page` checks so passive reCAPTCHA scripts do not reject valid full text.
- **Registry mismatch guards**: [[scholar-scraper/src/scholar_scraper/enrich.py]] strips inline JATS tags via `plain_title()`, enforces Crossref/PubMed DOI and title agreement, and preserves validated Europe PMC `pmcid` in `registry-abstract`.

## Verification

Compare extracted text and `retrieval_issues` against a saved fixture before changing backend order or validation rules.

Follow [[scholar-scraper/tests/test_pipeline.py]] for end-to-end backend ladder, extraction, and validation checks.

## Explore

Trace one retrieval across commands, source modules, and component diagrams.

- [[scholar-scraper-operation|Retrieve and identify a paper]]
- [[scholar-scraper-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at 5720e04500](https://github.com/wikip-co/scholar-scraper/blob/5720e045003bec1d370ff2c787aebb9806eb66ab/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
