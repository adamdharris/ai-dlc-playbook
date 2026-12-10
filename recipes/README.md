# recipes

Orientation for this folder. Audience: anyone, human or agent, who sets up or maintains a repo.

This folder holds recipes. A recipe sets up a repo to do one thing. Each recipe gives the lines to copy into `CLAUDE.md` or `.claude/settings.json`, a golden task to test them, and the steps to check the result.

| Recipe | Sets up |
|---|---|
| [STE](ste.md) | Agents write code comments, commit messages, PR descriptions, and Jira tickets in Simplified Technical English (STE). |
| [Claude Code settings](claude-settings.md) | Agents run safe git and shell commands without a prompt, ask before risky commands, and cannot run destructive ones. |

New repos get the STE recipe from the [CLAUDE.md template](../standards/claude-md-template.md). Existing repos must apply it by hand.

## Related

- [CLAUDE.md template](../standards/claude-md-template.md)
- [Claude Code settings template](../standards/claude-settings-template.md)
- [Steering evals](../standards/steering-evals.md)
