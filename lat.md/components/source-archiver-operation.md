# Preserve an evidence copy

The capture command reaches [[source-archiver/src/source_archiver/capture.py#capture_source]].

The selected tiers control which source representation is attempted. Inspect the chosen file, timestamp and metadata together. A publisher print page, a native PDF and a repository copy can have different pagination and wording.

The digest identifies the exact bytes. Store the matching metadata with the archive. A later download creates a different candidate for verification. Reusing offsets across byte revisions can associate a statement with unrelated text.

## Troubleshooting and verification

Run verify with the recorded metadata and request text output in a private directory.

Follow [[source-archiver/src/source_archiver/verify.py#verify]] and [[source-archiver/src/source_archiver/verify.py#read_article]] when a receipt reports the wrong coverage. Test modified bytes, unrelated titles and challenge HTML separately.

If the receipt is valid but the excerpt is missing, compare normalization and coverage before changing the parser. Keep a sharing operation separate. Check access rights and the resulting share URL before including a public copy in a citation.

See [[source-archiver-diagrams|the system views]] and [[source-archiver|the component overview]].

[Source at eb480c555c](https://github.com/wikip-co/source-archiver/blob/eb480c555c4cc42a160cf5246e7a4b4fadd07a64/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
