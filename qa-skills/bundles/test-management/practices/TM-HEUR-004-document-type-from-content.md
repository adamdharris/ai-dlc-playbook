---
type: heuristic
id: TM-HEUR-004
title: Identify a document's type from its content, not its title
bundle: test-management
layer: baseline
status: draft
obligation: heuristic
confidence: medium
sources:
- id: TM-SRC-002
  reference: 4.3.3 Documentation requirements; 3.117 test plan
- id: TM-SRC-001
  reference: —
related:
- TM-GLOSS-002
---

# Identify a document's type from its content, not its title

Test documents are named inconsistently: a "test strategy" may be what the standard calls a test plan, and a "test approach" may be a strategy ([TM-GLOSS-002](../glossary/TM-GLOSS-002-test-strategy-and-test-plan.md)). The standard itself doesn't require particular names.

When reviewing or checking an existing document, decide what it is from what it contains (risks and approach, schedule and staffing, results and recommendation), then check it against the matching template or checklist. If it's ambiguous, ask rather than guess.
