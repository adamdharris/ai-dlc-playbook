---
type: technique
id: DS-TECH-003
title: Domain testing
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-007
  reference: 3.1.1 Domain Testing
related:
- DS-TECH-001
- DS-TECH-002
---

# Domain testing

**Category.** Data-based (black-box). Generalises equivalence partitioning and boundary value analysis to partitions defined by **several interacting variables**, such as "height above 1.29 m and body mass index at least 30".

**Model.** Each partition is defined by conditions joined with AND, OR and NOT. Each condition is a **border**, closed (`<=`, `>=`, `=`) or open (`<`, `>`, `≠`).

**Coverage items.** Points relative to each border: **ON** (on or just inside it), **OFF** (just across it), **IN** (inside, not on it) and **OUT** (outside, not off it).

- **Simplified domain coverage:** an ON and an OFF point for each inequality border (more for `=` and `≠`).
- **Reliable domain coverage:** ON, OFF, IN and OUT points for each inequality border. Slightly more tests, considerably more defects found.

Points can be shared between borders to reduce the number of tests.

**Finds** wrong operators and wrong constants in conditions: the defects that make a calculation or eligibility rule give the wrong answer near its limits.
