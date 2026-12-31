# scholar-alerts

Track mail separately from the articles it mentions. A repeated alert can point to a paper already in the queue.

## Operating rule

Keep human triage when a later message repeats a paper. Filter stored identifiers before applying a sync limit. Commit each small batch before waiting on another mail request.

Start at [src/scholar_alerts/store.py#AlertStore](https://github.com/wikip-co/scholar-alerts/blob/0d02216e953bfb94dcda714750b706c7477aa42b/src/scholar_alerts/store.py#L88). See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/scholar-alerts/tree/0d02216e953bfb94dcda714750b706c7477aa42b/docs/diagrams) for the local flow.

## Verification

Compare the number of new message IDs with the number of article records. Replay a duplicate fixture and inspect the previous selection.

Follow [tests/test_store.py](https://github.com/wikip-co/scholar-alerts/blob/0d02216e953bfb94dcda714750b706c7477aa42b/tests/test_store.py) for the corresponding check or workflow.

## Explore

Trace one operation across the commands and the component diagrams.

- [[scholar-alerts-operation|From inbox to queue]]
- [[scholar-alerts-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at 0d02216e95](https://github.com/wikip-co/scholar-alerts/blob/0d02216e953bfb94dcda714750b706c7477aa42b/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
