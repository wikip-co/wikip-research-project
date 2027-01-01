# Resolve an agent instruction

Start with [[research-skills/scripts/install-links.sh]].

Inspect its selected agent directories and the discovered SKILL.md files before running it. A link makes a skill discoverable to an agent. Command installation, account access and runtime configuration remain separate.

Trace [[research-skills-playbook|skills/research-pipeline/SKILL.md]] from the intended task to its prerequisites. Identify the first step that contacts a service or writes state. Check the scope of the user's request before crossing that boundary.

## Troubleshooting and verification

If a skill is missing, inspect the resolved symlink and compare it with the active checkout.

If a command is missing, check the executable search path in the actual harness. An interactive shell and a service can use different environments.

Validate an instruction change on a read-only fixture. Check whether the agent finds the right executable and handles unavailable evidence without expanding its authority. Keep credentials, private packets and editorial feedback out of the skill.

See [[research-skills-diagrams|the system views]] and [[research-skills|the component overview]].

[Source at a9677ea7d8](https://github.com/wikip-co/research-skills/blob/a9677ea7d82b0af65ee6602700ba5a6f6c05591a/lat.md/operation.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
