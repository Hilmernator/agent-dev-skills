# Contributing

Issues and pull requests are welcome. For a vulnerability, follow [SECURITY.md](SECURITY.md) instead.

## Issues

The most useful report says what you asked the agent, what the skill did, and what it should have done. For a Blueprint page that reads badly, attach a screenshot, or the model if the code is public.

## Pull requests

- Change behaviour test first: a change to a script comes with a test that fails on the current code.
- Run the commands in the README's [Verification](README.md#verification) section.
- For a change to the page, also run `node skills/blueprint/scripts/qa.mjs PAGE.html` and look at the screenshots. The tests do not see a label that a line strikes through.
- Add a line to [CHANGELOG.md](CHANGELOG.md) under Unreleased: what changed, and what an existing installation must do.
- Record anything taken from elsewhere in [SOURCES.md](SOURCES.md), with its licence.
- Write in English.

By contributing you agree that your contribution is licensed under the [MIT License](LICENSE).
