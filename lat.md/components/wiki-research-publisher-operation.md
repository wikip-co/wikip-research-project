# Validate a plan and inspect its patch

Start with validate-plan and inspect the packet, plan and destination together.

[[wiki-research-publisher/src/wiki_research_publisher/validate.py]] checks the proposed structure. [[wiki-research-publisher/src/wiki_research_publisher/pipeline.py#run_draft]] prepares the draft and [[wiki-research-publisher/src/wiki_research_publisher/render.py]] renders the page changes.

Review exact ingredients, population, scope, citation markers, subsections and the surrounding existing text. Compare the base revision again before publication. A plan passing schema checks may still overstate the source.

## Troubleshooting and verification

Inspect [[wiki-research-publisher/src/wiki_research_publisher/git_pr.py#find_open_pr_duplicate]] before retrying a request with an uncertain outcome.

If a matching PR exists, compare its diff and destination. A network failure after submission may leave an open PR.

[[wiki-research-publisher/src/wiki_research_publisher/pipeline.py#run_publish]] crosses the publication boundary. Require explicit authority before invoking it. Verify the draft PR, merge and rendered page independently. Review edits in [[wiki-research-publisher/src/wiki_research_publisher/revise.py]] before considering a reusable rule.

See [[wiki-research-publisher-diagrams|the system views]] and [[wiki-research-publisher|the component overview]].

[Source at bedf68d74d](https://github.com/wikip-co/wiki-research-publisher/blob/bedf68d74dd2491c7201ac9652d468c89eb1eb6b/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
