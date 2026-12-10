---
type: activity
id: DS-ACT-002
title: Identify and group test conditions
bundle: test-design
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: DS-SRC-006
  reference: 1.4.1 Test Activities and Tasks; 1.4.4 Traceability between the Test Basis and Testware
- id: DS-SRC-007
  reference: 1.2.1 Test Analysis
- id: DS-SRC-003
  reference: 8.2.4 Activities and tasks (test design and implementation)
related:
- DS-PROC-001
- DS-GLOSS-002
- DS-GLOSS-009
- DS-RULE-001
- DS-RULE-002
---

# Identify and group test conditions

**Who.** The tester.

**What.**

- Break the test object into manageable parts, often following the way the product itself is structured, and group related test conditions into **feature sets** ([DS-GLOSS-009](../glossary/DS-GLOSS-009-feature-set.md)).
- Within each part, identify the **test conditions** ([DS-GLOSS-002](../glossary/DS-GLOSS-002-test-condition.md)): each distinct thing in the test basis that a test could verify, such as a business rule, a boundary, a state change, a scenario or a quality characteristic.
- Keep breaking a broad objective down until each condition is specific enough for a single test technique to be applied to it.
- Give each feature set and condition an identifier from the organisation's scheme ([DS-RULE-001](../rules/DS-RULE-001-unique-identifiers.md)), and record which items in the test basis it covers ([DS-RULE-002](../rules/DS-RULE-002-conditions-trace-to-test-basis.md)) and which risks it addresses.

**Output.** Test conditions, grouped and traceable, ready for prioritisation and design. They can be held as a list, a table, a mind map or scenarios in feature files.
