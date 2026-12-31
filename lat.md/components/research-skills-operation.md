# Resolve an agent instruction

Start with [scripts/install-links.sh](https://github.com/wikip-co/research-skills/blob/d555d85f60fc0154e5b2105c65975a09ae150fbb/scripts/install-links.sh).

Inspect its selected agent directories and the discovered SKILL.md files before running it. A link makes a skill discoverable to an agent. Command installation, account access and runtime configuration remain separate.

Trace [skills/research-pipeline/SKILL.md](https://github.com/wikip-co/research-skills/blob/d555d85f60fc0154e5b2105c65975a09ae150fbb/skills/research-pipeline/SKILL.md) from the intended task to its prerequisites. Identify the first step that contacts a service or writes state. Check the scope of the user's request before crossing that boundary.

## Troubleshooting and verification

If a skill is missing, inspect the resolved symlink and compare it with the active checkout.

If a command is missing, check the executable search path in the actual harness. An interactive shell and a service can use different environments.

Validate an instruction change on a read-only fixture. Check whether the agent finds the right executable and handles unavailable evidence without expanding its authority. Keep credentials, private packets and editorial feedback out of the skill.

See [[research-skills-diagrams|the system views]] and [[research-skills|the component overview]].

[Source at d555d85f60](https://github.com/wikip-co/research-skills/blob/d555d85f60fc0154e5b2105c65975a09ae150fbb/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
