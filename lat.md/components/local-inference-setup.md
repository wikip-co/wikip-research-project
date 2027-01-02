# local-inference-setup

Manage loopback-only systemd user units, model profiles, and health checks for local GPU inference.

## Operating rule

Inspect installed drop-ins, active GPU jobs, and memory caps before changing a profile. Run one large GPU workload at a time unless a pair was explicitly benchmarked.

- **Inputs:** Profile drop-ins in `systemd/profiles/`, tracked unit templates (`research-llm`, `medgemma-llm`, `nemotron-decision`, optional `clef2-backbone` and `clef2-llm`), and local GGUF/BF16 weights.
- **Entry points:** Start at [[local-inference-setup/scripts/install-systemd.sh]] for unit setup or [[local-inference-setup/scripts/swap-profile.sh]] for profile switches; verify live endpoints with [[local-inference-setup/scripts/check-health.sh]].
- **Safety stops:**
  - All shipped units bind strictly to loopback (`127.0.0.1`) and remain disabled at login.
  - Legacy `90..98-*.conf` drop-ins block overwrite until `--reconcile` backs them up explicitly.
  - Every `Conflicts=` unit is mirrored in `After=` for clean GPU handoff, with `MemoryMax=` and `MemorySwapMax=0` enforced.
  - Per `ADR-0011` and `ADR-0020` (after `EXP-0033`), stop Qwen4 before running optional Clef-2 scoring solo-GPU.
- **References:** See the [system handbook](https://wikip-co.github.io/wikip-research-project/) and [component diagrams](https://github.com/wikip-co/local-inference-setup/tree/6a4ab734378da06c4f52e1787c7e3d7247415f2c/docs/diagrams).

## Verification

Run the offline policy suite before touching live user units, then verify readiness and model identity after startup.

- Run `python3 -m unittest discover -s tests` covering [[local-inference-setup/tests/test_profiles.py]] (reconcile backups, loopback binding, `After=`/`Conflicts=` symmetry, memory caps, `systemd-analyze`) and [[local-inference-setup/scripts/nemotron-server.py#validate]].
- Distinguish warm restarts from uncached cold loads and record wall time separately from device bytes read.

## Explore

Trace one operation across the install, swap, health-check scripts, and component diagrams.

- [[local-inference-setup-operation|Readiness and profile changes]]
- [[local-inference-setup-diagrams|Architecture and behavior]]
- [All components](https://wikip-co.github.io/wikip-research-project/repositories/)

[Source at 6a4ab73437](https://github.com/wikip-co/local-inference-setup/blob/6a4ab734378da06c4f52e1787c7e3d7247415f2c/lat.md/lat.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
