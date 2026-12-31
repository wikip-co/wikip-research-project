# From inbox to queue

Start in [src/scholar_alerts/cli.py](https://github.com/wikip-co/scholar-alerts/blob/0d02216e953bfb94dcda714750b706c7477aa42b/src/scholar_alerts/cli.py).

The sync command uses the mail transport. For a saved fixture, use parse to inspect markup without writing SQLite or import-eml against an isolated database to exercise ingestion. Keep mailbox access separate from parser tests.

[src/scholar_alerts/parser.py](https://github.com/wikip-co/scholar-alerts/blob/0d02216e953bfb94dcda714750b706c7477aa42b/src/scholar_alerts/parser.py) identifies the alert topic and candidate links. [src/scholar_alerts/identity.py](https://github.com/wikip-co/scholar-alerts/blob/0d02216e953bfb94dcda714750b706c7477aa42b/src/scholar_alerts/identity.py) supplies the keys used to compare records. The same paper may appear in multiple messages. An article queue row and the incoming message that mentioned it have different lifetimes.

## Troubleshooting and verification

Use [src/scholar_alerts/store.py#AlertStore](https://github.com/wikip-co/scholar-alerts/blob/0d02216e953bfb94dcda714750b706c7477aa42b/src/scholar_alerts/store.py#L88) to trace existing_message_ids, ingest_messages and query_articles in order.

Compare stats before and after replaying one message. If counts rise twice, inspect transport filtering and key normalization before changing scoring.

Triage records an editorial preference. A later alert should retain it. Marking a paper processed can affect sibling alerts. Check the DOI and disposition first. A completed capture alone does not establish publication.

See [[scholar-alerts-diagrams|the system views]] and [[scholar-alerts|the component overview]].

[Source at 0d02216e95](https://github.com/wikip-co/scholar-alerts/blob/0d02216e953bfb94dcda714750b706c7477aa42b/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
