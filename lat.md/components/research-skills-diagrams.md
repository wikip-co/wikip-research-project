# research-skills diagrams

Visual architecture, symlink CLI surface, install flow, and lifecycle for distributing hardened agent skills.

Follow [[research-skills-operation|the operating guide]] alongside these views. The [editable gallery](https://github.com/wikip-co/research-skills/tree/24162dc454afaedad29907aa1ca42daf80452568/docs/diagrams) includes the source models and verification notes.

## Architecture

Skill repository, symlink installer, hardened `SKILL.md` boundaries, production tools, and standalone CLIs.

![research-skills Architecture](../assets/research-skills-architecture.png)

## Flow and failure paths

Skill discovery, non-symlink conflict safety stop, stale-link pruning, and contract validation exits.

![research-skills Flow and failure paths](../assets/research-skills-flow.png)

## Module dependencies

Installer script, `SKILL.md`, on-demand references, and `tests/test_skill_docs.py` contract checks.

![research-skills Module dependencies](../assets/research-skills-modules.png)

## Command entry points

`install-links.sh` modes (`install`, `--status`, `--uninstall`, `--target`) plus `unittest` verification.

![research-skills Command entry points](../assets/research-skills-cli.png)

## State machine

Symlink lifecycle across missing, linked, stale-pruned, and occupied non-symlink states.

![research-skills State machine](../assets/research-skills-lifecycle.png)

## Checked statechart

Bounded TLA+ verification of the owned-symlink removal path and refusal exits.

![research-skills Checked statechart](../assets/research-skills-statechart.png)

[Source at 24162dc454](https://github.com/wikip-co/research-skills/blob/24162dc454afaedad29907aa1ca42daf80452568/lat.md/diagrams.md) · [Project directory](https://wikip-co.github.io/wikip-research-project/repositories/)
