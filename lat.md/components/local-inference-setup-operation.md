# Readiness and profile changes

Inspect [scripts/install-systemd.sh](https://github.com/wikip-co/local-inference-setup/blob/21c27dc837961eda7db8297f6d92f6f9746f83af/scripts/install-systemd.sh) for the chosen model profile, unit and drop-ins.

Installation changes user service configuration. [scripts/swap-profile.sh](https://github.com/wikip-co/local-inference-setup/blob/21c27dc837961eda7db8297f6d92f6f9746f83af/scripts/swap-profile.sh) can interrupt ongoing work. Check active jobs, model residency and memory headroom before changing either.

Use [scripts/check-health.sh](https://github.com/wikip-co/local-inference-setup/blob/21c27dc837961eda7db8297f6d92f6f9746f83af/scripts/check-health.sh) to inspect the service and advertised model identity. The optional probe requests a real completion. Separate listening, ready and successfully completing a request in the recorded results.

## Troubleshooting and verification

For the decision service, inspect [scripts/nemotron-server.py](https://github.com/wikip-co/local-inference-setup/blob/21c27dc837961eda7db8297f6d92f6f9746f83af/scripts/nemotron-server.py) and [scripts/wait-nemotron.sh](https://github.com/wikip-co/local-inference-setup/blob/21c27dc837961eda7db8297f6d92f6f9746f83af/scripts/wait-nemotron.sh).

Measure cold starts after unrelated model work separately from warm restarts. Record wall time and bytes read. Keep the readiness window long enough for a cold load.

Check the intended model and memory limits before testing concurrent inference. Preserve the original service state and compare sequential work first. Do not start another model just to diagnose a missing endpoint.

See [[local-inference-setup-diagrams|the system views]] and [[local-inference-setup|the component overview]].

[Source at 21c27dc837](https://github.com/wikip-co/local-inference-setup/blob/21c27dc837961eda7db8297f6d92f6f9746f83af/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
