# Changelog

What changed in each version, newest first, and what an existing installation must do about it.

## Unreleased

Removed the seven skills by other authors (tdd, diagnosing-bugs, prototype, interview-me, doubt-driven-development, ponytail, asd-ste100): this repository now holds only my own four. An existing installation keeps its copies; install them from their authors' repositories from now on. Blueprint still checks its writing when asd-ste100 is installed beside it, and skips the check when it is not.

Blueprint opens on the map. Presenters can follow a request with the arrow keys, open explanations and sources on the current step, and return from a glossary definition with B. Graphite adds a dark theme. Refresh the installed Blueprint folder and render existing pages again to use these controls.

Added review-performance for report-only latency, throughput and memory investigations. Copy the skill folder into an existing installation or refresh the plugin to enable it.

## 0.1.0

First release as its own repository: blueprint, code-validation and qa-only, and the skills by other authors that I use beside them, each with its licence. These skills were developed and used in a private collection before; the history starts here.

Blueprint changes in this release: `rh.mjs --sync` copies design tokens from the path in `BLUEPRINT_TOKENS` instead of a fixed folder, the asd-ste100 linter is also found as the sibling skill in this repository, and feature queries split on letters of any language.
