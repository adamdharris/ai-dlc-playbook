---
type: activity
id: DS-ACT-010
title: Review test design
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-007
  reference: 5.2.2 Applying Review Techniques; 1.3.2 Quality Criteria for Test Cases
- id: DS-SRC-006
  reference: 3.2 Feedback and Review Process
related:
- DS-CHK-001
- DS-AC-007
- DS-AT-001
---

# Review test design

**Who.** Another tester, a developer or a business representative; for higher-risk areas, someone independent of the author.

**What.** Review test conditions, test cases and charters before they are relied on, using the review checklist ([DS-CHK-001](../templates/DS-CHK-001-test-design-review-checklist.md)). Choose a review approach that suits the material:

- **checklist-based:** work through the checklist item by item;
- **scenario-based:** walk through the tests as a user would use the product;
- **perspective-based:** each reviewer takes a viewpoint, such as user, developer or operator, and reviews from it.

Check in particular: every important test condition is covered; techniques are applied correctly; expected results are right and unambiguous; and the traceability is complete.

**Output.** Recorded review findings, fixed before the tests are used. In continuous flow, test code and feature files are reviewed through the same pull-request review as product code.
