# source-archiver

Bind every archived scholarly source to an immutable SHA-256 file and verify its extracted text, challenge status, and identity independently.

## Operating rule

A checksum proves byte identity only. Verify article identity, challenge markers, and readable coverage separately before citing or sharing a copy.

- Start at [[source-archiver/src/source_archiver/verify.py#verify]] for checksum, text extraction, and coverage checks.
- Check [[source-archiver/src/source_archiver/capture.py#capture_source]] for collision-safe capture directories and tier ordering.
- Check [[source-archiver/src/source_archiver/pdf_discovery.py#normalize_doi]] for canonical DOI normalization and exact-host PDF rules.
- See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/source-archiver/tree/ab688ffc4785d7a1e8e0fd2d7a630c7b56a50a7d/docs/diagrams) for local views.

## Safety stops and invariants

Preserve structural boundaries for downstream classification and fail closed on corrupt files or remote storage errors.

- **HTML block newlines**: `VisibleText` preserves `\n` around block tags while stripping hidden tags so downstream classifiers detect `References`/`Bibliography` cutoffs reliably.
- **Universal challenge & extension checks**: `verify` and `read_article` normalize file extensions case-insensitively and run challenge-marker checks on PDF (`pdftotext`), BioC JSON, HTML, Markdown, and `.abstract` files.
- **Structured verify errors**: Missing metadata or archive files raise `SourceNotFoundError`; corrupt metadata/JSON/PDF or existing `--text-out` paths raise `CaptureError`.
- **Collision-safe dirs & PMC ordering**: Capture directories append an 8-char random hex suffix with `mkdir(exist_ok=False)`; `prefer_chromium_for_pmc` promotes `chromium_pdf` to index `0` even without `http_raw`.
- **Canonical IDs & hardened Proton storage**: JATS/BioC normalize DOIs and `PMC<digits>` IDs; [[source-archiver/src/source_archiver/storage/proton_drive.py#ProtonDriveStorage]] enforces `create-folder` error checks and converts `TimeoutExpired`/`OSError` into `StorageError`.

## Verification

Test modified bytes, challenge PDFs/JSON, wrong titles, and corrupt metadata fixtures against isolated directories before promoting a capture.

Follow [[source-archiver/tests/test_verify.py]] for verification and identity regression checks.

## Explore

Trace one capture and verification pass across the commands and component diagrams.

- [[source-archiver-operation|Preserve an evidence copy]]
- [[source-archiver-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at ab688ffc47](https://github.com/wikip-co/source-archiver/blob/ab688ffc4785d7a1e8e0fd2d7a630c7b56a50a7d/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
