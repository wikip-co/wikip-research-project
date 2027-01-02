# local-inference-setup diagrams

Visual architecture, CLI surface, reconciled install flow, and service lifecycle for the local inference stack.

Follow [[local-inference-setup-operation|the operating guide]] alongside these views. The [editable gallery](https://github.com/wikip-co/local-inference-setup/tree/6a4ab734378da06c4f52e1787c7e3d7247415f2c/docs/diagrams) includes the source models and verification notes.

## Architecture

Loopback-only inference services (Qwen4, optional sequential Clef-2, and Nemotron Decision) on one shared GPU.

![local-inference-setup Architecture](../assets/local-inference-setup-architecture.png)

## Flow and failure paths

Reconciled profile installation, legacy drop-in refusal/backup, and readiness polling exits.

![local-inference-setup Flow and failure paths](../assets/local-inference-setup-flow.png)

## Module dependencies

Scripts, systemd unit templates, profile drop-ins, and policy tests mapped to each handoff.

![local-inference-setup Module dependencies](../assets/local-inference-setup-modules.png)

## Command entry points

Operator shell scripts mapped to Vulkan builds, reconciled unit installs, swaps, and multi-unit health checks.

![local-inference-setup Command entry points](../assets/local-inference-setup-cli.png)

## State machine

Service lifecycle transitions including GPU conflict handoff, startup warmup, and failure recovery.

![local-inference-setup State machine](../assets/local-inference-setup-lifecycle.png)

## Checked statechart

Bounded TLA+ verification of the readiness path and explicit failure exits.

![local-inference-setup Checked statechart](../assets/local-inference-setup-statechart.png)

[Source at 6a4ab73437](https://github.com/wikip-co/local-inference-setup/blob/6a4ab734378da06c4f52e1787c7e3d7247415f2c/lat.md/diagrams.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
