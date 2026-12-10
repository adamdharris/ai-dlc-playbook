# Contributing

Thank you for helping to improve this playbook.

Read [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) before you open an issue or a pull request.

## What to change

- Playbook chapters, standards, skills, and evals live in this repository.
- Organisation-specific values do not. Keep placeholders such as `PROJ-123`.
- Do not add client or employer names.

## How to propose a change

1. Open an issue, or comment on an existing issue, before a large change.
2. Fork the repository. Create a branch from `main`.
3. Name the branch `docs/<short-kebab-description>` for documentation. Use `fix/` or `chore/` for other work.
4. Change the docs in the same change as the behaviour they describe.
5. Follow ASD-STE100 in [recipes/ste.md](recipes/ste.md) and [standards/markdown-style-guide.md](standards/markdown-style-guide.md). The exception is `qa-skills/bundles/`, `qa-skills/src/`, and `qa-skills/agent-instructions.md`.
6. Do not contradict an accepted ADR. If you must, add an ADR that supersedes it.
7. Run the checks in [CLAUDE.md](CLAUDE.md) for the files you changed.
8. Open a pull request with the [template](.github/pull_request_template.md).
9. Write the commit subject in conventional-commit style, for example `docs(playbook): add Bolt review step`.

## Checks

On each pull request, GitHub Actions runs markdownlint, relative-link checks, and Mermaid checks. Changes under `qa-skills/` also run the bundle and skill checks.

## Licence of contributions

You license each contribution under the same licences as this repository. See [LICENSE](LICENSE). Documentation is CC BY 4.0. Code is Apache License 2.0.

## Security

Do not open a public issue for a vulnerability. Follow [SECURITY.md](SECURITY.md).
