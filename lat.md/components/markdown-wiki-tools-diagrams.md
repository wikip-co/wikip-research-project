# markdown-wiki-tools diagrams

Visual maps of the indexing, reference lookup, linting, and cache paths alongside [[markdown-wiki-tools-operation|the operating guide]].

The [editable gallery](https://github.com/wikip-co/markdown-wiki-tools/tree/965ab54423664eb8163a4437319c0b5341e4d013/docs/diagrams) holds the source specs, Mermaid files, and TLA+ cache verification report.

## Architecture

Inputs, BOM-safe frontmatter parsing, schema v2 SQLite cache, search/reference checks, and PR lint gate.

![markdown-wiki-tools Architecture](../assets/markdown-wiki-tools-architecture.png)

## Flow and failure paths

Step-by-step cache validation, parse path, and command dispatch.

![markdown-wiki-tools Flow and failure paths](../assets/markdown-wiki-tools-flow.png)

## Module dependencies

Python package dependencies from the CLI to parsers, models, and analyzers.

![markdown-wiki-tools Module dependencies](../assets/markdown-wiki-tools-modules.png)

## Command entry points

CLI subcommands and their structured JSON outputs.

![markdown-wiki-tools Command entry points](../assets/markdown-wiki-tools-cli.png)

## State machine

Lifecycle of a Markdown file in the index and cache.

![markdown-wiki-tools State machine](../assets/markdown-wiki-tools-lifecycle.png)

## Checked statechart

Bounded TLA+ model checking when a cached article record can be reused.

![markdown-wiki-tools Checked statechart](../assets/markdown-wiki-tools-statechart.png)

[Source at 965ab54423](https://github.com/wikip-co/markdown-wiki-tools/blob/965ab54423664eb8163a4437319c0b5341e4d013/lat.md/diagrams.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
