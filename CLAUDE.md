# ai-dlc-playbook

This repository holds the playbook, standards, skills, and evals for the AI-DLC method. The files are mostly Markdown. The code is the QA skills build in `qa-skills/` and the link checker in `scripts/`.

## Writing standard

All docs in this project use ASD-STE100 Simplified Technical English. This rule applies to people and to agents. See `recipes/ste.md`.

- Keep docs short.
- Use sentences of 20 words or fewer. Use the active voice. Give one instruction in each sentence.
- Write procedures as numbered imperative steps. Put a warning before the step it covers.
- Use one word for one meaning. Do not use contractions or "e.g.".
- Link to the source (code, `--help`) instead of copying it.
- Also follow `standards/markdown-style-guide.md`.
- Exception: `qa-skills/bundles/`, `qa-skills/src/`, and `qa-skills/agent-instructions.md` follow `qa-skills/bundles/_shared/conventions.md`.
- Exception: `CODE_OF_CONDUCT.md` is the Contributor Covenant text.

## Commands

- Check the Markdown links and anchors: `python scripts/check_links.py`
- Lint the Markdown: `npx markdownlint-cli2 "**/*.md"`. The rules are in `.markdownlint-cli2.jsonc`.
- Check the QA bundles: `python qa-skills/bundles/_tools/check_bundle.py qa-skills/bundles`
- Check the QA skills and agent: `python qa-skills/build_skills.py --check`
- CI runs these checks and a Mermaid check on each PR. See `.github/workflows/`.
- Delete `scripts/__pycache__/` and `qa-skills/__pycache__/` after you run Python.

## Layout

- `playbook/`: the method chapters.
- `standards/`: templates and reference standards. `standards/skills/` holds the skill definitions.
- `qa-skills/`: the QA knowledge bundles, the QA assistant agent and skills, the build, and the installer. See `qa-skills/README.md`. Do not edit the build output.
- `docs/adr/`: decisions of record. Supersede a decision. Do not argue it again.
- `recipes/`: short, copyable rules, such as the STE writing rules.
- `evals/`: eval fixtures and prompts. Do not edit a fixture to make an eval pass.
- `scripts/`: repository tools.

## Working agreements

- Change the docs in the same change as the behavior they describe.
- Name branches `docs/<short-kebab-description>`. Write commits in conventional-commit style, for example `docs(playbook): add Bolt review step`.
- Test a model-tier change with `standards/steering-evals.md` before you merge it. See `standards/model-selection.md`.

## Security

- Never commit credentials or tokens.
- Keep secrets in a secrets manager or in local environment variables. `.env` is gitignored.
- Public reports follow [SECURITY.md](SECURITY.md).
