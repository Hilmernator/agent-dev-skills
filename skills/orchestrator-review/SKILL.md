---
name: orchestrator-review
description: Run Harness Orchestrator on demand when the user asks for the review panel or a manual verification pass over uncommitted changes. Report the results without editing code.
---

# Run a review

Use the requested Git checkout. Never start a nested review from a reviewer process (`ORCHESTRATOR_TURN=1`). Run from the repository root. This checks the working tree against HEAD, including earlier uncommitted changes. It cannot review a committed branch range.

Verify that `orchestrator --help` advertises `--on-demand`. Preview with `orchestrator review --on-demand --dry-run`. Inspect the paths, missing skills, commands, reviewers and providers. The checkout's configuration takes precedence. Without one, this uses the Codex panel and detected linters in memory. It requires no hook installation.

If there are no changes, report that. Stop for missing prerequisites, an untrusted checkout, commands or data sharing outside the user's authorisation, or a requested scope the preview cannot cover. Explain the specific gap. Never install hooks, change settings, invent a task or silently switch providers.

Run `orchestrator review --on-demand` once and wait for completion. Let the CLI launch the reviewers and checks. For an explicitly requested retry of an interrupted run, use `orchestrator review --resume <run-id>`.

Report blockers with file locations, failed checks, missing reviewers and unmeasured performance claims. Distinguish checks that passed from checks that never ran. Only report approval for a complete successful review of the unchanged tree. Leave fixes, commits and pushes to a separate request.
