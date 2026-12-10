---
type: practice
id: DS-PRAC-009
title: AI-specific test levels and test types
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: medium
sources:
- id: DS-SRC-011
  reference: 6.2 Test levels; 6.3.3 Specialist data quality test types; 6.3.4 Specialist AI model test types; Annex D
- id: DS-SRC-008
  reference: 4.1 Product quality model structure
related:
- DS-PRAC-008
- DS-TECH-009
- DS-PRAC-006
- DS-DEC-003
---

# AI-specific test levels and test types

AI systems are tested with the same processes, documentation and techniques as other software, plus some test levels and test types of their own. This bundle doesn't cover how to design them: that belongs in the organisation's AI assurance framework. Testers need to know they exist, which risks each treats, and where its design is held.

**Additional test levels**

| Level | Test item | Typical risks treated |
|---|---|---|
| Data quality testing | The data used to build, tune or ground the model | Unsuitable, unrepresentative or contaminated data producing a poor model |
| Model testing | The model itself | Functional correctness of outputs; unwanted bias; robustness |

Both usually sit between unit testing and integration testing, and can repeat.

**Data quality test types**

| Test type | Checks |
|---|---|
| Data governance | Data use follows policies and law, including privacy and intellectual property |
| Data provenance | Sources are trustworthy and secure; no poisoning; test data hasn't leaked into training data |
| Data representativeness | Data reflects what the system will meet in use |
| Data sufficiency | There is enough data, balanced across the cases that matter |
| Dataset constraints | Values obey logical constraints and are internally consistent |
| Unwanted bias | Data and outputs don't treat groups unfairly |
| Feature testing, label correctness | Only where the organisation trains its own models |

**AI model test types**

| Test type | Checks |
|---|---|
| Model suitability review | The chosen model suits the problem and every context it will be used in |
| Model performance testing | Correctness measures (such as accuracy, precision, recall) against acceptance criteria, reported with a confidence interval ([DS-RULE-007](../rules/DS-RULE-007-coverage-claims-name-criterion.md)) |
| Adversarial testing | Inputs crafted to make the model misbehave or bypass its constraints, such as prompt injection |
| Drift testing | Performance in production hasn't degraded as conditions or the model change |
| Explainability testing | People can understand what influenced an output |
| Model documentation review | The model's capabilities and limitations are documented well enough to judge its risks |

**Techniques from this bundle that carry over** to AI test design: equivalence partitioning of input categories, random testing from realistic distributions ([DS-TECH-010](../techniques/DS-TECH-010-random-testing.md)), metamorphic testing where there's no exact expected answer ([DS-TECH-009](../techniques/DS-TECH-009-metamorphic-testing.md)), and the oracle strategies in [DS-PRAC-006](DS-PRAC-006-choosing-a-test-oracle.md). Knowledge-based components are checked with [DS-PRAC-008](DS-PRAC-008-static-testing-of-rule-and-knowledge-bases.md).

**Organisation values.** Where AI test design is held, and who owns it.
