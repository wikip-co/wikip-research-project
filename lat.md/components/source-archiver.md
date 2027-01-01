# source-archiver

Bind the capture to an immutable file and check the extracted text against the intended paper.

## Operating rule

A matching hash establishes byte identity. Check article identity and usable text separately. Keep a local receipt even when sharing is unavailable.

Start at [[source-archiver/src/source_archiver/verify.py#verify]]. See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/source-archiver/tree/749b567d2bce677f1c97b4d4fce659e614047ba9/docs/diagrams) for the local flow.

## Verification

Run an altered-file fixture and a wrong-title fixture. Public sharing needs a separate decision about rights and access.

Follow [[source-archiver/tests/test_verify.py]] for the corresponding check or workflow.

## Explore

Trace one operation across the commands and the component diagrams.

- [[source-archiver-operation|Preserve an evidence copy]]
- [[source-archiver-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at 749b567d2b](https://github.com/wikip-co/source-archiver/blob/749b567d2bce677f1c97b4d4fce659e614047ba9/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
