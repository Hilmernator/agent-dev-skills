# Agent dev skills

Four skills I use with coding agents (Claude Code, Codex). Security has its own repository: [agent-security-skills](https://github.com/Hilmernator/agent-security-skills).

| Skill | Use it for |
| --- | --- |
| [blueprint](skills/blueprint/SKILL.md) | Draw the architecture of a codebase or a feature as one HTML page where every box cites the code behind it. |
| [code-validation](skills/code-validation/SKILL.md) | Review the uncommitted diff before a commit, without editing anything. |
| [qa-only](skills/qa-only/SKILL.md) | Exercise a feature through its real entry point and report reproducible failures, without fixing code. |
| [review-performance](skills/review-performance/SKILL.md) | Measure latency, throughput or memory on a representative workload and report the evidence. |

## Install

Copy the skill folders you want into `~/.claude/skills/` (Claude Code) or `~/.agents/skills/` (Codex), or enable the repository as a plugin. Blueprint needs Node 22.12+ and `npm ci --prefix skills/blueprint/scripts`.

## Licence

MIT ([LICENSE](LICENSE)). The AWS Architecture Icons in Blueprint fall under AWS's terms; see [SOURCES.md](SOURCES.md).
