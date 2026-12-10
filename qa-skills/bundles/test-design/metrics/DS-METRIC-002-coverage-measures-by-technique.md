---
type: metric
id: DS-METRIC-002
title: Coverage measures by technique
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-006
  reference: 4.2 Black-Box Test Techniques; 4.3 White-Box Test Techniques
- id: DS-SRC-007
  reference: 3.1 to 3.3
- id: DS-SRC-005
  reference: clause 6 Test coverage measurement
- id: DS-SRC-011
  reference: 6.4.3 Common test coverage measures; 6.4.4.1 Specification-based test coverage measures for AI models
related:
- DS-RULE-007
- DS-GLOSS-005
---

# Coverage measures by technique

Coverage for a technique = coverage items exercised ÷ coverage items identified.

| Technique | Coverage items |
|---|---|
| Equivalence partitioning | Partitions |
| Boundary value analysis | Boundary values (2-value) or boundary values and neighbours (3-value) |
| Domain testing | ON, OFF (and IN, OUT) points per border |
| Combinatorial testing | Parameter-value pairs (pairwise) or base choices |
| Decision table testing | Feasible columns |
| State transition testing | States, valid transitions, all transitions, N-switches or round trips |
| Scenario-based testing | Scenarios |
| CRUD testing | Operations in the CRUD matrix |
| Statement and branch testing | Statements; branches |
| Syntax testing | No agreed measure; report grammar rules and mutation kinds covered |
| Metamorphic, random, experience-based | No recognised coverage measure; report what was done instead |
| AI model performance | Not a coverage measure as such: report the correctness measure with the number of cases and a confidence interval ([DS-RULE-007](../rules/DS-RULE-007-coverage-claims-name-criterion.md)) |

Always report with the criterion named and alongside requirements coverage ([DS-RULE-007](../rules/DS-RULE-007-coverage-claims-name-criterion.md)).
