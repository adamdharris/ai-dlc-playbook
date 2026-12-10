# Agentic structure reference

Use this file only for **Structure** work or structure-focused findings in
**Detect**.

## 1. Balance the two loads

- **Context load**: Always-loaded material in the agent's context window each
  turn. Keep this minimal and high-density.
- **Cognitive load**: The human cost of knowing which documents exist and when
  to reach for them. Spend this where human judgment matters.

## 2. Information hierarchy and progressive disclosure

Structure content across three tiers:

1. **In-file steps**: ordered, imperative actions the agent executes
2. **In-file reference**: definitions, rules, and constraints consulted on
   demand
3. **Disclosed reference**: sibling files or docs reached through explicit
   context pointers

**Branching rule**: Inline what every execution branch requires. Push behind a
pointer what only specific branches touch.

## 3. Context pointers

- Name the out-of-context material and the exact trigger for loading it.
- Front-load the leading word so the trigger is obvious at the start of the
  line.
- Use one trigger per distinct branch.
- Announce when and why to fetch, not a full summary of the payload.

## 4. Checkable completion criteria

Every operational step must end on a clear, observable completion condition.

- **Clarity**: The agent can distinguish done from not-done with a verifiable
  condition.
- **Demand**: The criterion forces the necessary investigative legwork instead
  of inviting a shallow pass.

## 5. Prompt the positive

- State the positive target behaviour, not only the prohibition.
- If a prohibition is necessary, follow it immediately with the approved
  alternative.

## 6. Leading words

Anchor instructions on established concepts already present in model priors,
such as *tight loop*, *tracer bullet*, *idempotency key*, or
*red-green-refactor*.
