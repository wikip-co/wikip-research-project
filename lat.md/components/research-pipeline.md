# research-pipeline

Coordinate retrieval, verification, writing and audit for one paper at a time. Private statement extraction has a separate output.

## Operating rule

Bind every suggestion to a verified source and a stable range in normalized text. Rank highlights separately from collecting statements. Retain null results and the experimental model.

Start at [[research-pipeline/lib/controller.py#Job]]. See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/research-pipeline/tree/f6aa253d1fd09ff855527254db7758898661fbb0/docs/diagrams) for the local flow.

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

[Source at f6aa253d1f](https://github.com/wikip-co/research-pipeline/blob/f6aa253d1fd09ff855527254db7758898661fbb0/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
