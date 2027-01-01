# research-pipeline

Coordinate retrieval, verification, writing and audit for one paper at a time. Private statement extraction has a separate output.

## Operating rule

Bind every suggestion to a verified source and a stable range in normalized text. Rank highlights separately from collecting statements. Retain null results and the experimental model.

Start at [[research-pipeline/lib/controller.py#Job]]. See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/research-pipeline/tree/d253fe65661763472ac6193cc3b2138e4686682b/docs/diagrams) for the local flow.

## Verification

Compare the same archived input before and after a parser change. A successful quote check cannot establish whether a paraphrase is accurate.

Follow [[research-pipeline/tests/test_statements.py]] for the corresponding check or workflow.

## Source sections

Read the extraction guide before changing statement selection.

- [[research-pipeline-statements]] — Private statement extraction, highlight ranking and regression cases.

## Explore

Trace one operation across the commands and the component diagrams.

- [[research-pipeline-operation|From verified source to an editorial decision]]
- [[research-pipeline-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at d253fe6566](https://github.com/wikip-co/research-pipeline/blob/d253fe65661763472ac6193cc3b2138e4686682b/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
