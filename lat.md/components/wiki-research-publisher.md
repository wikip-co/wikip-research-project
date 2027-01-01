# wiki-research-publisher

Apply a validated plan to an isolated content checkout and produce a proposed change.

## Operating rule

Review destination, duplicate references and the diff before publication. An accepted statement is only one input to page approval.

Start at [[wiki-research-publisher/src/wiki_research_publisher/pipeline.py#run_publish]]. See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/wiki-research-publisher/tree/bedf68d74dd2491c7201ac9652d468c89eb1eb6b/docs/diagrams) for the local flow.

## Verification

Compare the base revision and proposed patch. Check the pull request receipt separately from a merged page and its deployment.

Follow [[wiki-research-publisher/tests/test_pipeline.py]] for the corresponding check or workflow.

## Explore

Trace one operation across the commands and the component diagrams.

- [[wiki-research-publisher-operation|Validate a plan and inspect its patch]]
- [[wiki-research-publisher-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at bedf68d74d](https://github.com/wikip-co/wiki-research-publisher/blob/bedf68d74dd2491c7201ac9652d468c89eb1eb6b/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
