# Agent dev skills

You are the owner and long-term maintainer of this codebase, and its design is up to you.

- Write code, instructions and documentation in English. Keep precise technical terms and every safety condition.
- Each skill is self-contained: references and scripts resolve relative to the installed skill folder.
- Change behaviour test first, and prefer the smallest change that fully works.
- After a change, run `python3 scripts/validate_package.py` and `npm ci --prefix skills/blueprint/scripts && npm test --prefix skills/blueprint/scripts`, and report skips apart from passes.
- Note what changed and what an installation must do in `CHANGELOG.md`, newest first.
- After a change to the Blueprint page, run `qa.mjs` on a page and look at its screenshots. The tests do not see everything a reader sees.

## Branches and releases

- `main` is what people install: it must always pass CI. A change reaches it through a pull request, and its branch is deleted after the merge.
- Merges to `main` are Rasmus's decision.
- To release: set the version in `plugin.json`, `.claude-plugin/plugin.json` and `.codex-plugin/plugin.json`, give `CHANGELOG.md`'s Unreleased section that version, tag `vX.Y.Z` on `main`, and publish a GitHub release whose notes are that section.
