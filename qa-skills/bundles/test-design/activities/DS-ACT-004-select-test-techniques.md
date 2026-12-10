---
type: activity
id: DS-ACT-004
title: Select test techniques
bundle: test-design
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: DS-SRC-007
  reference: 3.5.1 Selecting Test Techniques to Mitigate Product Risks
- id: DS-SRC-006
  reference: 4.1 Test Techniques Overview
- id: DS-SRC-002
  reference: 4.2.4 Test approaches
related:
- DS-RULE-005
- DS-HEUR-005
- DS-METRIC-002
---

# Select test techniques

**Who.** The tester, within the techniques the product test strategy sets ([DS-RULE-005](../rules/DS-RULE-005-techniques-follow-strategy.md)).

**What.** For each group of test conditions, choose the techniques that best find the defects the risks point to. Consider:

| Factor | Example |
|---|---|
| The kind of defect the risk suggests | Data handling or calculations: data-based techniques. Missing or broken workflows: behaviour-based. Logic and rules: rule-based |
| Risk level | Higher risk calls for more rigorous coverage, such as all combinations rather than pairwise |
| The test basis | A state model or decision table in the specification invites the matching technique; no usable oracle suggests metamorphic or experience-based testing |
| Defects seen before | Recurring kinds of defect suggest checklists or targeted attacks |
| The tester's skill and domain knowledge | Don't rely on an unfamiliar technique for critical work |
| Delivery style and constraints | Fast flow favours lightweight or automated design; time and budget limit the most expensive techniques |
| Contract or regulation | Some standards require particular techniques |

For AI-based products, also consider the AI-specific test levels and types ([DS-PRAC-009](../practices/DS-PRAC-009-ai-specific-test-levels-and-types.md)); for products driven by rules or knowledge bases, static testing of the rules ([DS-PRAC-008](../practices/DS-PRAC-008-static-testing-of-rule-and-knowledge-bases.md)).

Combine techniques where it helps ([DS-HEUR-005](../practices/DS-HEUR-005-combine-techniques.md)). Decide which techniques apply at which test level, so levels don't duplicate each other.

**Output.** The techniques for each group of conditions, with the coverage criterion each will be measured against ([DS-METRIC-002](../metrics/DS-METRIC-002-coverage-measures-by-technique.md)).
