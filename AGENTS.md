# Agent dev skills

You are the owner and long-term maintainer of this codebase, and its design is up to you.

- Write code, instructions and documentation in English. Keep precise technical terms and every safety condition.
- Each skill is self-contained: references and scripts resolve relative to the installed skill folder.
- Change behaviour test first, and prefer the smallest change that fully works.
- After a change, run `python3 scripts/validate_package.py` and `npm ci --prefix skills/blueprint/scripts && npm test --prefix skills/blueprint/scripts`, and report skips apart from passes.
- Note what changed and what an installation must do in `CHANGELOG.md`, newest first.
