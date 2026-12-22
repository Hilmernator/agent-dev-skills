# Agent dev skills

[![CI](https://github.com/Hilmernator/agent-dev-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/Hilmernator/agent-dev-skills/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/Hilmernator/agent-dev-skills)](https://github.com/Hilmernator/agent-dev-skills/releases)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-blue.svg)](LICENSE)

Four skills for coding agents (Claude Code, Codex): one that draws the architecture of a codebase from its code, and three that review and test without editing anything.

![A step of a request in Blueprint: the map with the connection lit, what happens in the step, why, and the two lines of code that show it](docs/blueprint-present.png)

| Skill | Use it for |
| --- | --- |
| [blueprint](skills/blueprint/SKILL.md) | Draw the architecture of a codebase or a feature as one HTML page where every box cites the code behind it. |
| [code-validation](skills/code-validation/SKILL.md) | Review the uncommitted diff before a commit, without editing anything. |
| [qa-only](skills/qa-only/SKILL.md) | Exercise a feature through its real entry point and report reproducible failures, without fixing code. |
| [review-performance](skills/review-performance/SKILL.md) | Measure latency, throughput or memory on a representative workload and report the evidence. |

Security has its own repository: [agent-security-skills](https://github.com/Hilmernator/agent-security-skills).

## Quick start

In Claude Code:

```
/plugin marketplace add Hilmernator/agent-dev-skills
/plugin install agent-dev-skills@agent-dev-skills
```

Then ask for what you want:

- "Blueprint this repository."
- "Blueprint how sign-in works, end to end."
- "Show what this branch changes in the architecture."
- "Validate my changes before I commit."
- "QA the checkout flow, report only."

For Codex, or to pick single skills, copy the folders you want from `skills/` into `~/.agents/skills/` (Codex) or `~/.claude/skills/` (Claude Code).

## Blueprint

An architecture diagram is only useful while you can trust it. Blueprint keeps the architecture as a model in which every component, connection and step names a file and its lines, and it refuses to draw a model whose citations do not exist.

![The overview of a page: each area of the system as one box, with labelled connections between them](docs/blueprint-overview.png)

- **Follow a request.** Pick a flow and step through it with the arrow keys. Each step says what happens and why, and opens the code that shows it.
- **Present it.** P fills the screen, with the step written large under the map.
- **See what is missing.** The page says whether every file and every way in is accounted for, and lists what is not.
- **Keep it true.** `check` names each citation whose code has changed since, and `update` brings the page up to date.
- **Plan and compare.** `sketch` draws a change before it is built, and `diff` shows what a branch changes.

The result is one HTML file that works offline. [The Blueprint README](skills/blueprint/scripts/README.md) has every command and how the page is made.

Blueprint draws what the code describes. It does not prove that the code is deployed, and it does not review security.

Before you run it on private code:

- A page embeds excerpts of the source. Share it as you would share the code.
- The commands that write a model for you (`build`, `cover`, `update`, `sketch`, `view`, and `diff` when it draws a branch) send code to the Claude Code or Codex CLI. The skill text says exactly what is sent.

## Requirements

| Skill | Needs |
| --- | --- |
| blueprint | Node 22.12 or later, and `npm ci --prefix <skill folder>/scripts` once. The agent runs it on first use. The optional browser check needs Chrome. |
| The other three | Nothing beyond the agent and the project's own tools. |

## Verification

```sh
python3 scripts/validate_package.py
npm ci --prefix skills/blueprint/scripts
npm test --prefix skills/blueprint/scripts
```

CI runs the same commands on every pull request.

## Contributing and security

See [CONTRIBUTING.md](CONTRIBUTING.md). Report a vulnerability privately, as [SECURITY.md](SECURITY.md) says. [CHANGELOG.md](CHANGELOG.md) lists what each version changes.

## Licence

MIT ([LICENSE](LICENSE)). The AWS Architecture Icons in Blueprint fall under AWS's terms; see [SOURCES.md](SOURCES.md). The pictures above show [aws-samples/bedrock-chat](https://github.com/aws-samples/bedrock-chat), which is not affiliated with this project.
