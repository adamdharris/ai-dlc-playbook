---
type: practice
id: DS-PRAC-008
title: Static testing of rule and knowledge bases
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-011
  reference: 6.3.5 Static testing of knowledge engineering systems; Annex D Table D.2
- id: DS-SRC-007
  reference: 3.3.1 Decision Table Testing
- id: DS-SRC-006
  reference: 3.2 Feedback and Review Process
related:
- DS-TECH-005
- DS-ACT-010
- DS-PRAC-009
---

# Static testing of rule and knowledge bases

Where a product's behaviour comes from encoded rules or knowledge (a business rules engine, an expert system, an ontology or a knowledge graph), many defects are in the structure of that knowledge and can be found without running anything. Check it with static analysis tools, queries over the knowledge base, and reviews with domain experts.

**What to look for**

| Problem | Example |
|---|---|
| Contradiction | Two rules reach different conclusions from the same conditions |
| Ambiguity | A term or condition can be read more than one way, so rules interact unpredictably |
| Redundancy | Two rules or knowledge items say the same thing |
| Subsumption | One rule is a special case of another and adds nothing, or silently overrides it |
| Impossible conditions | A rule's conditions can never occur in the real domain |
| Unreachable rules | No input can ever trigger the rule |
| Dead rules | A rule fires but its conclusion is never used |
| Cycles | Rules that can trigger each other endlessly |
| Incorrect items | A rule or fact that is simply wrong, or out of date |

**Techniques that help.** Modelling the rules as a decision table exposes gaps, overlaps and contradictions, and the checksum check shows them ([DS-TECH-005](../techniques/DS-TECH-005-decision-table-testing.md)). For knowledge graphs, queries can find orphaned entities, duplicates, broken relationships, cycles and items with no recorded source.

**Then test dynamically** what static checks can't settle: constraints that break at run time, and contradictory or unintended outputs from realistic inputs.
