# Readiness and profile changes

Inspect [[local-inference-setup/scripts/install-systemd.sh]] for the chosen model profile, unit and drop-ins.

Installation changes user service configuration. [[local-inference-setup/scripts/swap-profile.sh]] can interrupt ongoing work. Check active jobs, model residency and memory headroom before changing either.

Use [[local-inference-setup/scripts/check-health.sh]] to inspect the service and advertised model identity. The optional probe requests a real completion. Separate listening, ready and successfully completing a request in the recorded results.

## Troubleshooting and verification

For the decision service, inspect [[local-inference-setup/scripts/nemotron-server.py]] and [[local-inference-setup/scripts/wait-nemotron.sh]].

Measure cold starts after unrelated model work separately from warm restarts. Record wall time and bytes read. Keep the readiness window long enough for a cold load.

Check the intended model and memory limits before testing concurrent inference. Preserve the original service state and compare sequential work first. Do not start another model just to diagnose a missing endpoint.

See [[local-inference-setup-diagrams|the system views]] and [[local-inference-setup|the component overview]].

The decision adapter checks the state, question instructions and attention layout in [[local-inference-setup/scripts/nemotron-server.py#validate]] before calling the model.

[Source at e5686cc4ca](https://github.com/wikip-co/local-inference-setup/blob/e5686cc4ca1ca631b2e17ec78e331ffa01a8ca76/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
