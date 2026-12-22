# Changelog

What changed in each version, newest first, and what an existing installation must do about it.

## 0.2.0

An existing installation: refresh the plugin, or copy the skill folders again. Run `npm ci` in Blueprint's `scripts` folder, and render existing pages again to get the new map.

Blueprint draws one line between two components, whatever the direction. A reply or a second call runs along the first call's line and no longer takes a detour round the diagram. Measured on the whole-system view of two public repositories: crossings went from 35 to 13 in bedrock-chat and from 5 to 6 in aws-serverless-shopping-cart. No line is drawn through a label any more, and labels that share a short line stand above and below it. `qa.mjs` also prints how readable each view is: text size, crossings and detours.

The repository can be added as a plugin marketplace (`/plugin marketplace add Hilmernator/agent-dev-skills`). It has CI, a security policy and a contribution guide.

Removed the seven skills by other authors (tdd, diagnosing-bugs, prototype, interview-me, doubt-driven-development, ponytail, asd-ste100): this repository now holds only my own four. An existing installation keeps its copies; install them from their authors' repositories from now on. Blueprint still checks its writing when asd-ste100 is installed beside it, and skips the check when it is not.

Blueprint opens on the map. Presenters can follow a request with the arrow keys, open explanations and sources on the current step, and return from a glossary definition with B. Graphite adds a dark theme.

Added review-performance for report-only latency, throughput and memory investigations.

## 0.1.0

First release as its own repository: blueprint, code-validation and qa-only, and the skills by other authors that I use beside them, each with its licence. These skills were developed and used in a private collection before; the history starts here.

Blueprint changes in this release: `rh.mjs --sync` copies design tokens from the path in `BLUEPRINT_TOKENS` instead of a fixed folder, the asd-ste100 linter is also found as the sibling skill in this repository, and feature queries split on letters of any language.
