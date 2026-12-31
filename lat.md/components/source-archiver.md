# source-archiver

Bind the capture to an immutable file and check the extracted text against the intended paper.

## Operating rule

A matching hash establishes byte identity. Check article identity and usable text separately. Keep a local receipt even when sharing is unavailable.

Start at [src/source_archiver/verify.py#verify](https://github.com/wikip-co/source-archiver/blob/3a9c4b3c511d80c8f6175f48f627df3bbdb602d6/src/source_archiver/verify.py#L57). See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/source-archiver/tree/3a9c4b3c511d80c8f6175f48f627df3bbdb602d6/docs/diagrams) for the local flow.

## Verification

Run an altered-file fixture and a wrong-title fixture. Public sharing needs a separate decision about rights and access.

Follow [tests/test_verify.py](https://github.com/wikip-co/source-archiver/blob/3a9c4b3c511d80c8f6175f48f627df3bbdb602d6/tests/test_verify.py) for the corresponding check or workflow.

## Explore

Trace one operation across the commands and the component diagrams.

- [[source-archiver-operation|Preserve an evidence copy]]
- [[source-archiver-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at 3a9c4b3c51](https://github.com/wikip-co/source-archiver/blob/3a9c4b3c511d80c8f6175f48f627df3bbdb602d6/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
