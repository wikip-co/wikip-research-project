# Preserve an evidence copy

The `capture` command reaches [[source-archiver/src/source_archiver/capture.py#capture_source]] to acquire an immutable local copy and bind it to `metadata.json`.

- **Directory & tiers**: `_create_archive_dir` allocates `<timestamp>-<slug>-<8-hex>` atomically (`mkdir(exist_ok=False)`) to prevent 1-second concurrent collisions. When `prefer_chromium_for_pmc` is enabled on a PMC URL, `chromium_pdf` is promoted to first tier even when `http_raw` is omitted.
- **Canonical IDs**: [[source-archiver/src/source_archiver/pdf_discovery.py#normalize_doi]] strips `doi:`/`doi.org/`, queries/fragments, publisher suffixes (`/full`, `/abstract`, `/pdf`, `.pdf`, etc.), and unbalanced punctuation while preserving balanced parentheses; `pmc_bioc` and `europe_pmc` normalize numeric PMC IDs to `PMC<digits>` and enforce exact DOI match.
- **Immutability**: Store `metadata.json` alongside the archived bytes; a later re-download produces a distinct SHA-256 and cannot share passage offsets with an earlier revision.
- **Remote upload**: Keep sharing separate in [[source-archiver/src/source_archiver/storage/proton_drive.py#ProtonDriveStorage]], which fails closed on non-`"already exists"` `create-folder` errors and converts CLI timeouts into `StorageError`.

## Troubleshooting and verification

Run `verify` with `metadata.json` and a fresh `--text-out` path in a private directory via [[source-archiver/src/source_archiver/verify.py#verify]] and [[source-archiver/src/source_archiver/verify.py#read_article]].

- **Structured failures**: Missing metadata or archive files emit `SourceNotFoundError` (`source_not_found`); checksum mismatch, malformed metadata/BioC/abstract JSON, unreadable PDF, or existing `--text-out` emit `CaptureError` (`capture_error`).
- **Block newlines & extensions**: File extensions are matched case-insensitively; HTML extraction (`VisibleText`) preserves block-level newlines so downstream classifiers locate `References`/`Bibliography` cutoffs.
- **Interstitial detection**: Challenge markers are checked across PDF (`pdftotext`), BioC JSON, HTML, Markdown, and `.abstract` snapshots.
- **Coverage review**: If checksums pass but an excerpt is missing, compare extracted text normalization and coverage (`full` vs `abstract_or_partial` vs `abstract`) before changing parsers.

See [[source-archiver-diagrams|the system views]] and [[source-archiver|the component overview]].

[Source at ab688ffc47](https://github.com/wikip-co/source-archiver/blob/ab688ffc4785d7a1e8e0fd2d7a630c7b56a50a7d/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
