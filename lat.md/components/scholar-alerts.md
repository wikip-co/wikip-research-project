# scholar-alerts

Track mail separately from the articles it mentions. A repeated alert can point to a paper already in the queue.

## Operating rule

Keep human triage when a later message repeats a paper. Filter stored identifiers before applying a sync limit. Commit each small batch before waiting on another mail request.

Start at [[scholar-alerts/src/scholar_alerts/store.py#AlertStore]]. See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/scholar-alerts/tree/24c24fb5f4072ded6925d607acd2b112147efa05/docs/diagrams) for the local flow.

## Verification

Compare the number of new message IDs with the number of article records. Replay a duplicate fixture and inspect the previous selection.

Follow [[scholar-alerts/tests/test_store.py]] for the corresponding check or workflow.

## Explore

Trace one operation across the commands and the component diagrams.

- [[scholar-alerts-operation|From inbox to queue]]
- [[scholar-alerts-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at 24c24fb5f4](https://github.com/wikip-co/scholar-alerts/blob/24c24fb5f4072ded6925d607acd2b112147efa05/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
