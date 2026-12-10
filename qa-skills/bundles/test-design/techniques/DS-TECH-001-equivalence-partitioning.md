---
type: technique
id: DS-TECH-001
title: Equivalence partitioning
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-006
  reference: 4.2.1 Equivalence Partitioning
- id: DS-SRC-005
  reference: 5.2.1 Equivalence partitioning
related:
- DS-TECH-002
- DS-TECH-003
---

# Equivalence partitioning

**Category.** Data-based (black-box).

**Model.** Divide the possible inputs (and outputs, or other data) into **partitions** that the product should treat the same way. Include **invalid** partitions as well as valid ones.

**Coverage items.** The partitions. 100% coverage means each partition is exercised by at least one test case. Coverage = partitions exercised ÷ partitions identified.

**Design tips.** Test each invalid partition on its own, so one invalid value doesn't hide another. Where there are several inputs, each partition still needs covering; combinations are a matter for combinatorial testing ([DS-TECH-004](DS-TECH-004-combinatorial-testing.md)).

**Applies at** any test level, for functional and non-functional testing (for example input values for performance or usability tests).

**Limits.** Coverage is only as good as the partitions. If the partitions miss requirements, a high coverage figure means little ([DS-RULE-007](../rules/DS-RULE-007-coverage-claims-name-criterion.md)).
