# Agent-facing structure rules

Use these rules when the document is consumed by an agent, or when running **Structure** or **Detect** mode against agent-facing text.

## Information hierarchy

Split content into three tiers:

1. **In-file steps**: The ordered, imperative actions the agent always needs.
2. **In-file reference**: Short definitions or constraints that every branch consults.
3. **Disclosed reference**: Deep or conditional material moved into sibling files and reached through explicit context pointers.

Apply the branching rule: inline what every branch needs; disclose what only specific branches touch.

## Context pointers

- Front-load the trigger word.
- Use one pointer per distinct branch.
- State when and why to fetch the extra material; do not summarize the whole payload.

## Checkable completion criteria

Every operational step must end on an observable done/not-done condition.

- Good: "Every modified table has a migration file."
- Bad: "Ensure migrations look good."

Make the criterion demanding enough that the agent must do the investigative work.

## Positive steering

- State the approved action, not only the forbidden one.
- If a prohibition is necessary, pair it immediately with the positive alternative.

## Leading words

Prefer established technical concepts with strong priors such as `tight loop`, `tracer bullet`, `idempotency key`, and `red-green-refactor`.

## Detect mode output

When auditing agent-facing text, report each finding as:

- **Quoted line**: exact text from the draft
- **Pattern**: violated rule
- **Fix**: 1-line plain-English correction
