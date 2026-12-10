---
name: high-signal-writing
description: Edit drafts into sharp, high-signal technical writing or structure agent-facing documents with progressive disclosure and checkable completion criteria. Use when editing docs, ADRs, PRs, skills, `CLAUDE.md`, or auditing text for AI slop or agent friction.
---

# High-signal writing

Edits human-facing engineering prose or restructures agent-facing instructions
without loading both disciplines by default.

## Inputs

- The draft text to edit, structure, or audit.
- The audience: human-facing or agent-facing.
- The author's natural voice traits when preserving existing prose.

## Outputs

- **Edit**: revised draft plus a concise `## What changed` section.
- **Structure**: refactored instruction set with sharper hierarchy and checkable
  completion criteria.
- **Detect**: structured findings with quoted text, violated pattern, and a
  1-line fix.

## Mode selection

1. Classify the request before editing.
2. Load only the support file for the active branch:
   - **Edit** -> [High-signal prose reference](high-signal-prose.md)
   - **Structure** -> [Agentic structure reference](agentic-structure.md)
   - **Detect** -> whichever reference matches the finding, or both if needed
3. If the request mixes prose editing and agentic restructuring, finish one
   mode first, then run the second mode explicitly.

## Steps

### Mode 1: Edit

1. Read the full draft and identify its point, technical claims, and voice.
2. Read [high-signal-prose.md](high-signal-prose.md) and apply only the prose
   rules relevant to the draft.
3. Verify the result against [eval.md](eval.md).
4. Output the revised text followed by `## What changed`.

### Mode 2: Structure

1. Identify the primary execution path, conditional branches, and current
   context load.
2. Read [agentic-structure.md](agentic-structure.md) and refactor the document
   around explicit steps, context pointers, and checkable completion bounds.
3. Verify the result against [eval.md](eval.md).
4. Output the refactored instruction set.

### Mode 3: Detect

1. Decide whether each finding is prose slop, agentic friction, or both.
2. Read the matching support file or files, then scan the text against those
   rules only.
3. For every finding, output the exact quoted line, the violated pattern, and a
   1-line fix.
4. Do not rewrite the draft, score it, or guess authorship.
5. Verify the report against [eval.md](eval.md).

## Rules

- Preserve the author's real technical voice unless the request is pure
  restructuring.
- Keep deep reference in the support files instead of copying it into the main
  skill flow.
- End the final output with `Reviewed by: ___`.

## Verification

- The active mode is explicit.
- Only the needed support file or files were loaded for that mode.
- The output satisfies [eval.md](eval.md).
- Detect mode quotes exact text and gives a concrete 1-line fix.
