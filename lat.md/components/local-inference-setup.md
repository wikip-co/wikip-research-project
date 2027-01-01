# local-inference-setup

Manage local inference profiles, health checks and model services used by the controller.

## Operating rule

Inspect installed overrides before profile changes. Record the expected model identity, prior service state and cold start deadline. Preserve the working rollback path.

Start at [[local-inference-setup/scripts/install-systemd.sh]]. See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/local-inference-setup/tree/e5686cc4ca1ca631b2e17ec78e331ffa01a8ca76/docs/diagrams) for the local flow.

## Verification

Verify the expected model after readiness. Distinguish a warm restart from an uncached read and measure device reads separately from wall time.

Follow [[local-inference-setup/tests/test_profiles.py]] for the corresponding check or workflow.

## Explore

Trace one operation across the commands and the component diagrams.

- [[local-inference-setup-operation|Readiness and profile changes]]
- [[local-inference-setup-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at e5686cc4ca](https://github.com/wikip-co/local-inference-setup/blob/e5686cc4ca1ca631b2e17ec78e331ffa01a8ca76/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
