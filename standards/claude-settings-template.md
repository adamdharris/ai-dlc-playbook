---
owner: platform-enablement
audience: developers
reviewed: 2026-10-26
review-cadence: quarterly
---

# Claude Code Settings Template

Starter permission rules for the Claude Code settings file in a new repo. Audience: the pod that sets up the repo. Rationale: [Chapter 03](../playbook/03-tooling-strategy.md#hooks-and-permissions).

## How to use it

1. Copy the block below to `.claude/settings.json` in the repo root.
2. Add the test, lint and build commands of the repo to `allow`. See [Adding project commands](#adding-project-commands).
3. Commit `.claude/settings.json`. The team then shares the same rules.
4. Keep personal rules in `.claude/settings.local.json`. Git must ignore that file.

To use the rules in all your own repos, put them in `~/.claude/settings.json` instead.

## The template

```json
{
  "$schema": "https://json.schemastore.org/claude-code-settings.json",
  "permissions": {
    "allow": [
      "Bash(git status *)",
      "Bash(git log *)",
      "Bash(git diff *)",
      "Bash(git show *)",
      "Bash(git grep *)",
      "Bash(git blame *)",
      "Bash(git ls-files *)",
      "Bash(git rev-parse *)",
      "Bash(git remote -v)",
      "Bash(git fetch *)",
      "Bash(git pull)",
      "Bash(git pull *)",
      "Bash(git branch *)",
      "Bash(git switch *)",
      "Bash(git stash *)",
      "Bash(git add *)",
      "Bash(git commit *)",
      "Bash(git apply *)",
      "Bash(git worktree list *)",

      "Bash(gh repo view *)",
      "Bash(gh pr view *)",
      "Bash(gh pr list *)",
      "Bash(gh pr diff *)",
      "Bash(gh pr checks *)",

      "Bash(ls *)",
      "Bash(cat *)",
      "Bash(head *)",
      "Bash(tail *)",
      "Bash(wc *)",
      "Bash(grep *)",
      "Bash(rg *)",
      "Bash(diff *)",
      "Bash(pwd)",
      "Bash(which *)",
      "Bash(sed -n *)"
    ],
    "ask": [
      "Bash(git push *)",
      "Bash(git merge *)",
      "Bash(git rebase *)",
      "Bash(git reset *)",
      "Bash(git checkout *)",
      "Bash(git restore *)",
      "Bash(git clean *)",
      "Bash(git tag *)",
      "Bash(git branch -D *)",
      "Bash(git stash drop *)",
      "Bash(git stash clear *)",
      "Bash(sed *-i*)",
      "Bash(rm *)"
    ],
    "deny": [
      "Bash(git push *--force*)",
      "Bash(git push * -f*)",
      "Bash(git push -f*)",
      "Bash(git reset --hard*)",
      "Bash(git commit *--no-verify*)",
      "Bash(rm -rf *)",
      "Read(./.env)",
      "Read(./.env.*)"
    ]
  }
}
```

## How Claude Code applies the rules

Claude Code checks `deny` first, then `ask`, then `allow`. The first list that matches wins. A narrow `ask` rule therefore overrides a wide `allow` rule. For example, `git branch -D` asks, but `git branch` with other arguments does not.

| List | What goes in it |
|---|---|
| `allow` | Commands that read, or that change only the local repo. |
| `ask` | Commands that change the remote, rewrite history, or discard work. |
| `deny` | Commands that must never run without a person at the keyboard, and secret files. |

Claude Code checks each part of a command chain (`&&`, `;`, `|`) on its own. A chain runs without a prompt only when each part is allowed.

## Adding project commands

Add the commands the pod runs many times a day. Use the narrowest pattern that works.

```json
"Bash(python -m pytest *)",
"Bash(npm run test *)",
"Bash(npm run lint *)",
"Bash(dbt build *)"
```

Do not add these patterns to `allow`:

- `Bash(gh repo *)` or `Bash(gh *)`. These allow `gh repo delete`.
- `Bash(python -)`, `Bash(node -e *)` or `Bash(bash -c *)`. These run any code.
- `Bash(awk *)`, `Bash(sed *)` or `Bash(find *)`. These can write files, delete files or run commands. The template allows only `sed -n`, which prints lines.
- One-off commands that you approved once. Delete them from `settings.local.json` at the weekly consolidation.

## Known limits

- A deny rule matches text. It does not catch every form of a command, for example a force push through an alias. Keep `git push` in `ask` so a person sees each push.
- `git pull --rebase` matches `Bash(git pull *)`, so it runs without a prompt. Move `git pull` to `ask` if your pod does not want that.
- `sed -n` can still write a file with the `w` command, and GNU `sed` can run a command with `e`. The `sed *-i*` ask rule catches only in-place edits.
- These rules are a convenience. They do not replace branch protection on the remote.

## Related

- [CLAUDE.md Template](claude-md-template.md)
- [Skill Template](skill-template.md)
- [Chapter 06: Shift-Left Security](../playbook/06-security-shift-left.md)
