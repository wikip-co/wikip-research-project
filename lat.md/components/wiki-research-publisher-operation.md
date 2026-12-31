# Validate a plan and inspect its patch

Start with validate-plan and inspect the packet, plan and destination together.

[src/wiki_research_publisher/validate.py](https://github.com/wikip-co/wiki-research-publisher/blob/0c822f8f9132d0e1730ec5442c4efb73724074d6/src/wiki_research_publisher/validate.py) checks the proposed structure. [src/wiki_research_publisher/pipeline.py#run_draft](https://github.com/wikip-co/wiki-research-publisher/blob/0c822f8f9132d0e1730ec5442c4efb73724074d6/src/wiki_research_publisher/pipeline.py#L39) prepares the draft and [src/wiki_research_publisher/render.py](https://github.com/wikip-co/wiki-research-publisher/blob/0c822f8f9132d0e1730ec5442c4efb73724074d6/src/wiki_research_publisher/render.py) renders the page changes.

Review exact ingredients, population, scope, citation markers, subsections and the surrounding existing text. Compare the base revision again before publication. A plan passing schema checks may still overstate the source.

## Troubleshooting and verification

Inspect [src/wiki_research_publisher/git_pr.py#find_open_pr_duplicate](https://github.com/wikip-co/wiki-research-publisher/blob/0c822f8f9132d0e1730ec5442c4efb73724074d6/src/wiki_research_publisher/git_pr.py#L33) before retrying a request with an uncertain outcome.

If a matching PR exists, compare its diff and destination. A network failure after submission may leave an open PR.

[src/wiki_research_publisher/pipeline.py#run_publish](https://github.com/wikip-co/wiki-research-publisher/blob/0c822f8f9132d0e1730ec5442c4efb73724074d6/src/wiki_research_publisher/pipeline.py#L136) crosses the publication boundary. Require explicit authority before invoking it. Verify the draft PR, merge and rendered page independently. Review edits in [src/wiki_research_publisher/revise.py](https://github.com/wikip-co/wiki-research-publisher/blob/0c822f8f9132d0e1730ec5442c4efb73724074d6/src/wiki_research_publisher/revise.py) before considering a reusable rule.

See [[wiki-research-publisher-diagrams|the system views]] and [[wiki-research-publisher|the component overview]].

[Source at 0c822f8f91](https://github.com/wikip-co/wiki-research-publisher/blob/0c822f8f9132d0e1730ec5442c4efb73724074d6/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
