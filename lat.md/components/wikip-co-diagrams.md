# wikip.co diagrams

Visual architecture, build commands, CI decision flow, and lifecycle for generating and publishing `wikip.co`.

Follow [[wikip-co-operation|the operating guide]] alongside these views. The [editable gallery](https://github.com/wikip-co/wikip.co/tree/eec5911565403d209b59137e469b3a45251e8fff/docs/diagrams) includes the source models and verification notes.

## Architecture

Content dispatch, CI `unittest` gate, filtered post preparation, Hexo build, and conditional Docker publishing.

![wikip.co Architecture](../assets/wikip-co-architecture.png)

## Flow and failure paths

Test gate, content SHA selection, single-pass mtime staging, Hexo build, and no-op Docker skip paths.

![wikip.co Flow and failure paths](../assets/wikip-co-flow.png)

## Module dependencies

Workflow, preparation scripts, exclusion list, tests, theme templates, and Node 20 Dockerfile.

![wikip.co Module dependencies](../assets/wikip-co-modules.png)

## Command entry points

Local build helpers, `unittest` suite, and `npm --prefix site` Hexo scripts mapped to outputs.

![wikip.co Command entry points](../assets/wikip-co-cli.png)

## State machine

Release states from scheduled trigger through tests, build, site publish, no-op skip, and image push.

![wikip.co State machine](../assets/wikip-co-lifecycle.png)

## Checked statechart

Bounded TLA+ verification of the site publication path and explicit failure exits.

![wikip.co Checked statechart](../assets/wikip-co-statechart.png)

[Source at eec5911565](https://github.com/wikip-co/wikip.co/blob/eec5911565403d209b59137e469b3a45251e8fff/lat.md/diagrams.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
