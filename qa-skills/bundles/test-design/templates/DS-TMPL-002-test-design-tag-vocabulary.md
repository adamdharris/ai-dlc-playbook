---
type: template
id: DS-TMPL-002
title: Test design tag vocabulary
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: medium
sources:
- id: DS-SRC-009
  reference: Keywords (tags)
- id: DS-SRC-001
  reference: —
related:
- DS-RULE-004
- DS-PRAC-002
- DS-AT-003
---

# Test design tag vocabulary

Tags that carry test design information on features and scenarios, where tests are written in Gherkin; the same values go in fields where tests are kept in a test management tool. The organisation records the actual identifier formats and permitted values in its organisation layer.

**Controlled tags** (exact form, validated):

| Tag | On | Carries |
|---|---|---|
| `@fs-<id>` | Feature | Feature set identifier |
| `@tc-<id>` | Scenario | Test condition identifier |
| `@<requirement-key>` | Feature, scenario | Traceability to the test basis, in the form the test management tool recognises |
| `@risk-<id>` | Feature, scenario | Product risk addressed |
| `@priority-<rating>` | Feature, scenario | Priority, using the risk register's rating values unchanged |
| `@technique:<name>` | Scenario | Technique applied |
| `@untestable` | Scenario | Blocked: the requirement has no identifiable acceptance criterion and an issue has been raised |

**`@technique:` values:** `equivalence-partitioning`, `boundary-value`, `domain`, `combinatorial`, `decision-table`, `state-transition`, `scenario`, `crud`, `metamorphic`, `random`, `syntax`, `error-guessing`, `checklist`. White-box testing has no value here: it lives in code ([DS-PRAC-003](../practices/DS-PRAC-003-gherkin-patterns-by-technique.md)).

**Free tags** such as `@smoke`, `@regression` or `@manual` are allowed for selecting tests to run, and aren't validated.

**Comments** (`#`) are for the tester's reasoning only. Never put identifiers, traceability, priority or technique in comments; tools don't read them.
