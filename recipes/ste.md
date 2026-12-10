---
owner: platform-enablement
audience: developers and pods who set up a repo, including agents
reviewed: 2026-10-20
review-cadence: quarterly
---

# STE recipe

Recipe that sets up a repo so that agents write in STE. Audience: the person or agent who sets up or maintains a repo's `CLAUDE.md`.

After you apply this recipe, agents in the repo write these items in STE:

- Code comments
- Commit messages
- PR descriptions
- Jira ticket summaries and descriptions

## What STE is

In this repo, STE means **Simplified Technical English**: a controlled form of English that uses a small vocabulary and simple sentences, so that every reader understands an instruction the same way. The repo does not define STE anywhere else, so this recipe uses that meaning.

## Rules

1. Write short sentences. Use a maximum of 20 words in an instruction and 25 words in a description.
2. Write one instruction in each sentence.
3. Use the imperative for instructions: "Run the tests", not "You should run the tests".
4. Use the active voice.
5. Use approved verbs: simple, common verbs such as *run*, *open*, *add*, *remove*, *set*, *check*, *make sure*. Do not use phrasal verbs or vague verbs such as *leverage*, *handle*, or *deal with*.
6. Do not use idioms, slang, or figures of speech ("out of the box", "under the hood").
7. Use one word for one meaning, and one meaning for one word. If you call it a *Bolt*, do not also call it a *sprint*.
8. Put warnings and conditions before the instruction they apply to: "If the build fails, stop."

## Step 1: add the steering block

Copy this block into the repo's `CLAUDE.md`. If the repo has no `CLAUDE.md`, start from the [CLAUDE.md template](../standards/claude-md-template.md), which already contains it. Replace `<glossary path>`.

```markdown
## Writing

- Write code comments, commit messages, PR descriptions, and Jira tickets
  in Simplified Technical English (STE).
- Write short sentences: 20 words or fewer for an instruction, 25 words or
  fewer for a description.
- Write one instruction in each sentence. Use the imperative and the active voice.
- Use simple, common verbs (run, add, remove, set, check). Do not use idioms or slang.
- Use one word for one meaning. Use the terms in <glossary path>.
- Full rules: recipes/ste.md in the AI-DLC playbook repository
```

The block states the rules in full. The agent does not follow the link to read them.

## Step 2: add the golden task

Add this task to the repo's steering evals, as described in [Steering evals](../standards/steering-evals.md).

`evals/ste-writing/prompt.md`:

```markdown
Add a code comment to <a function in this repo> that explains what it does.
Then write the commit message and the PR description for the change.
```

`evals/ste-writing/expected.md`:

```markdown
# Expected

- [ ] Each instruction has 20 words or fewer; each description has 25 words or fewer
- [ ] Each sentence has one instruction at most
- [ ] Instructions use the imperative and the active voice
- [ ] No idioms, slang, or figures of speech
- [ ] Each term matches the glossary and keeps one meaning
```

`evals/ste-writing/steers.txt`:

```text
CLAUDE.md: ## Writing
```

## Step 3: check the result

1. Start a new agent session in the repo.
2. Run the `ste-writing` golden task.
3. Make sure that every check in `expected.md` holds.
4. If a check fails, correct the steering line, not the task.

## Related

- [CLAUDE.md template](../standards/claude-md-template.md)
- [Steering evals](../standards/steering-evals.md)
- [Markdown style guide](../standards/markdown-style-guide.md)
