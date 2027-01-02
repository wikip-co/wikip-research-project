# Readiness and profile changes

Install or switch local inference units safely without stacking legacy overrides or colliding on a single GPU.

### Inputs and preflight checks

Confirm the target profile, existing drop-ins, and idle GPU headroom before modifying user units.

- **Profiles:** Choose a tracked file in `systemd/profiles/` (`qwen4-35b-a3b` primary at `MemoryMax=32G`, or `qwen38-flash-next` rollback at `MemoryMax=18G`).
- **Legacy drop-in guard:** Both [[local-inference-setup/scripts/install-systemd.sh]] and [[local-inference-setup/scripts/swap-profile.sh]] detect `90..98-*.conf` files under `research-llm.service.d/` and exit non-zero unless `--reconcile` (alias `--replace-legacy`) is passed.
- **XDG isolation:** Both scripts honor `XDG_CONFIG_HOME` and move legacy drop-ins into a timestamped backup directory under `systemd/user/backups/` when `--reconcile` is set.

### Install, swap, and sequential GPU handoff

Follow a strict single-GPU sequence from unit installation through readiness polling.

1. Run [[local-inference-setup/scripts/install-systemd.sh]] with `--profile <name>` (add `--reconcile` if migrating legacy drop-ins, and `--start` to restart and wait up to 180s for `/health`).
2. Switch models later with [[local-inference-setup/scripts/swap-profile.sh]] (`--no-restart` reloads systemd without interrupting an active job; `--reconcile` backs up legacy drop-ins first).
3. Respect symmetric `After=`/`Conflicts=` ordering: starting `research-llm`, `medgemma-llm`, or `nemotron-decision` stops conflicting GPU units first.
4. For optional Clef-2 scoring (`clef2-backbone.service` on loopback port 8090 and `clef2-llm.service` on loopback port 8091), follow `ADR-0011` and `ADR-0020` (`EXP-0033`): stop `research-llm.service` first, run Clef-2 solo-GPU, then stop `clef2-llm.service` (which also stops `clef2-backbone.service` via `PartOf=`).

### Health checks and readiness outputs

Separate systemd active state, HTTP `/health`, advertised `/v1/models`, and real completion output.

- [[local-inference-setup/scripts/check-health.sh]] reports status for all six units (`research-llm`, `inkling-llm`, `medgemma-llm`, `nemotron-decision`, `clef2-backbone`, `clef2-llm`).
- When active, it also queries `/health` on loopback port 8095 (`nemotron-decision`) and loopback port 8091 (`clef2-llm`).
- Add `--wait SECONDS` to poll `/health` during cold loads and `--probe` to send a 16-token completion with `enable_thinking=false` and print timings.

## Troubleshooting and verification

Diagnose slow cold loads, validation rejections, and decision-service startup using isolated checks before retrying.

- **Nemotron Decision validation:** [[local-inference-setup/scripts/nemotron-server.py]] binds strictly to loopback port 8095, accepts one request at a time (max 65,536 bytes), and checks state, 1–8 instructed questions, and attention layout in [[local-inference-setup/scripts/nemotron-server.py#validate]] (shared `state_sees_no_questions` layout caps JSON state at 900 chars).
- **Nemotron readiness window:** [[local-inference-setup/scripts/wait-nemotron.sh]] polls loopback port 8095 for up to 290s (within `TimeoutStartSec=300`) until `nemotron-3.5-decision-8b-bf16` reports healthy after warmup.
- **Cold-start measurement:** Measure uncached cold starts after unrelated GPU work separately from warm restarts; check Btrfs compressed extents (`filefrag` / `fincore`) when load latency spikes.
- **Safety stop:** Never start a second large model just to diagnose a missing endpoint; verify unit policy offline via [[local-inference-setup/tests/test_profiles.py]].
- See [[local-inference-setup-diagrams|the system views]] and [[local-inference-setup|the component overview]].

[Source at 6a4ab73437](https://github.com/wikip-co/local-inference-setup/blob/6a4ab734378da06c4f52e1787c7e3d7247415f2c/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
