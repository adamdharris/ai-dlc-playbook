---
type: checklist
id: DS-CHK-001
title: Test design review checklist
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-007
  reference: 1.3.2 Quality Criteria for Test Cases; 5.2.2 Applying Review Techniques
- id: DS-SRC-006
  reference: 3.2 Feedback and Review Process
related:
- DS-ACT-010
- DS-AT-001
- DS-AC-007
---

# Test design review checklist

For reviewing test conditions and test cases ([DS-ACT-010](../activities/DS-ACT-010-review-test-design.md)). Record each row as met, partly met, not met or not applicable.

| # | Check |
|---|---|
| 1 | Scope is clear: what is and isn't covered, and the test basis used |
| 2 | Every in-scope basis item has a test condition, and every condition traces back ([DS-RULE-002](../rules/DS-RULE-002-conditions-trace-to-test-basis.md)) |
| 3 | Every referenced requirement has an acceptance criterion, or an issue is raised ([DS-RULE-003](../rules/DS-RULE-003-conditions-need-acceptance-criteria.md)) |
| 4 | Identifiers are unique and follow the scheme ([DS-RULE-001](../rules/DS-RULE-001-unique-identifiers.md)) |
| 5 | Priorities come from the risk register ([DS-RULE-006](../rules/DS-RULE-006-priority-from-product-risk.md)) |
| 6 | Techniques are those the strategy sets, and are applied correctly ([DS-RULE-005](../rules/DS-RULE-005-techniques-follow-strategy.md)) |
| 7 | Coverage items for each technique are covered, with the criterion stated |
| 8 | Negative cases and quality characteristics are included where relevant |
| 9 | Expected results are correct, specific and come from a stated oracle |
| 10 | Test cases are feasible, necessary (no duplicates), understandable, consistent, precise, complete and concise |
| 11 | Test data and environment needs are stated, including protection of sensitive data |
| 12 | Assistant-generated tests are labelled and have been reviewed |
