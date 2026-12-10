---
type: technique
id: DS-TECH-005
title: Decision table testing
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-006
  reference: 4.2.3 Decision Table Testing
- id: DS-SRC-007
  reference: 3.3.1 Decision Table Testing
- id: DS-SRC-005
  reference: 5.2.6 Decision table testing; 5.2.7 Cause-effect graphing
related:
- DS-TECH-004
---

# Decision table testing

**Category.** Rule-based (black-box).

**Model.** A table of **conditions** and **actions**, where each column (rule) is a combination of condition values and the actions that follow.

**Coverage items.** The feasible columns. Coverage = columns exercised ÷ feasible columns.

**Working with the table.**

- A full table has a column for every combination; it grows quickly. **Minimise** it by merging columns with the same actions that differ in only one condition, marking that condition "don't care" ("–"). Remove infeasible columns first.
- Check the table with the business: consistent, feasible, complete and correct, with no overlapping rules. A checksum (how many full-table columns each minimised column stands for, summed) shows gaps or overlaps.
- **For high-risk rules, don't minimise:** test every feasible column of the full table.

**Cause-effect graphing** is a related technique that models causes and effects as a Boolean graph and derives the decision table from it; useful where conditions interact in complex ways.

**Applies to** business rules at any level; especially where an outcome depends on several conditions at once. Building the table often exposes missing or conflicting rules in the specification.
