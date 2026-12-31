# local-inference-setup

Manage local inference profiles, health checks and model services used by the controller.

## Operating rule

Inspect installed overrides before profile changes. Record the expected model identity, prior service state and cold start deadline. Preserve the working rollback path.

Start at [scripts/install-systemd.sh](https://github.com/wikip-co/local-inference-setup/blob/21c27dc837961eda7db8297f6d92f6f9746f83af/scripts/install-systemd.sh). See the [system handbook](https://wikip-co.github.io/wikip-research-project/) for handoffs and [component diagrams](https://github.com/wikip-co/local-inference-setup/tree/21c27dc837961eda7db8297f6d92f6f9746f83af/docs/diagrams) for the local flow.

## Verification

Verify the expected model after readiness. Distinguish a warm restart from an uncached read and measure device reads separately from wall time.

Follow [tests/test_profiles.py](https://github.com/wikip-co/local-inference-setup/blob/21c27dc837961eda7db8297f6d92f6f9746f83af/tests/test_profiles.py) for the corresponding check or workflow.

## Explore

Trace one operation across the commands and the component diagrams.

- [[local-inference-setup-operation|Readiness and profile changes]]
- [[local-inference-setup-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at 21c27dc837](https://github.com/wikip-co/local-inference-setup/blob/21c27dc837961eda7db8297f6d92f6f9746f83af/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
