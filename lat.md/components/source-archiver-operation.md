# Preserve an evidence copy

The capture command reaches [[source-archiver/src/source_archiver/capture.py#capture_source]].

The selected tiers control which source representation is attempted. Inspect the chosen file, timestamp and metadata together. A publisher print page, a native PDF and a repository copy can have different pagination and wording.

The digest identifies the exact bytes. Store the matching metadata with the archive. A later download creates a different candidate for verification. Reusing offsets across byte revisions can associate a statement with unrelated text.

## Troubleshooting and verification

Run verify with the recorded metadata and request text output in a private directory.

Follow [[source-archiver/src/source_archiver/verify.py#verify]] and [[source-archiver/src/source_archiver/verify.py#read_article]] when a receipt reports the wrong coverage. Test modified bytes, unrelated titles and challenge HTML separately.

If the receipt is valid but the excerpt is missing, compare normalization and coverage before changing the parser. Keep a sharing operation separate. Check access rights and the resulting share URL before including a public copy in a citation.

See [[source-archiver-diagrams|the system views]] and [[source-archiver|the component overview]].

[Source at ea445996a0](https://github.com/wikip-co/source-archiver/blob/ea445996a095d0f774606f7b0dfa519a7c05d86f/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
