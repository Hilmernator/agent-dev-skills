# Security policy

## Reporting a vulnerability

Report privately through GitHub: open the repository's **Security** tab and choose **Report a vulnerability**, or go straight to [the advisory form](https://github.com/Hilmernator/agent-dev-skills/security/advisories/new). Do not open a public issue for a vulnerability.

Please include the version or commit, the skill and script involved, what an attacker controls, what happens, and the smallest reproduction you have.

Only the latest release receives fixes.

## In scope

The code and instructions in this repository, for example:

- Blueprint putting the value of a secret, or anything from a real `.env` file, into a model, a page or a prompt.
- Blueprint sending a git-ignored file to the Claude Code or Codex CLI.
- Blueprint writing to the repository it analyses.
- Text in an analysed repository that runs as script when the finished page is opened.
- A script acting on instructions planted in the analysed code.

## Out of scope

- Vulnerabilities in a project that these skills looked at. Report those to that project.
- A wrong box, a missing part or a missed defect. That is the quality of the result: open an ordinary issue.
- Text in a repository that steers the agent's own reasoning. Every agent that reads untrusted code shares that limit. It is in scope when a script of this repository acts on such text, as above.
