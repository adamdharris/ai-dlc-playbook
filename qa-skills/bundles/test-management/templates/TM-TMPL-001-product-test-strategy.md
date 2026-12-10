---
type: template
id: TM-TMPL-001
title: Product test strategy
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-002
  reference: 4.2.7 Test strategy contents
- id: TM-SRC-004
  reference: 7.2 Test plan; Annex E (example test plan)
- id: TM-SRC-010
  reference: 2.2 Process Area 2.2 Test Planning
- id: TM-SRC-008
  reference: 5.1.1 Purpose and content of a test plan
- id: TM-SRC-007
  reference: 1.4 The Project Test Strategy
- id: TM-SRC-014
  reference: 6.2 Test levels; 6.3 Test types
related:
- TM-ACT-005
- TM-ACT-006
- TM-PROC-002
- TM-DEC-001
- TM-CHK-002
- TM-AC-005
- TM-AC-006
- TM-PRAC-005
---

# Product test strategy

A short page per product, kept where the team works and linked from the release test plans. It is agreed before build starts ([TM-ACT-006](../activities/TM-ACT-006-agree-product-test-strategy.md)) and updated for each release, not rewritten. Aim for two to four pages; link to detail rather than copying it.

Sections marked **required** must be present; if one doesn't apply, say so and why. Other sections are **recommended**.

| # | Section | What it records | |
|---|---|---|---|
| 1 | Product and release | The product, the release or releases covered, the strategy version and its approval | Required |
| 2 | Risk tier and tailoring | The product's risk tier, and any departures from the organisation test strategy, each with its reason and approver | Required |
| 3 | Scope | Features and components in scope; what is out of scope and why; test items and their versions | Required |
| 4 | Risks addressed | Every top-band risk from the product risk register, with its test response (levels, types, depth); a link to the full register | Required |
| 5 | Test approach | Test levels and who owns each (for AI-based products, including data quality testing and model testing, and where their design is held); test types; techniques; static testing (reviews, static analysis); independence; what is automated and where it runs; how retesting and regression are scoped | Required |
| 6 | Entry and exit criteria | Test completion criteria matched to the techniques (for example a coverage measure); what a work item needs before testing starts; what "done" includes; what a release needs before it goes ahead, written so each can be checked; when testing is suspended and what lets it resume | Required |
| 7 | Environments and data | Environments used for each kind of testing and how they differ from production; test data sources and how personal or sensitive data is protected | Required |
| 8 | Release-level testing | Testing that needs the integrated release: system, acceptance, security and performance testing, with their own criteria where needed | Recommended |
| 9 | Stakeholders, roles and skills | Who has an interest in the testing; who does what, including reviewers and approvers; skills or training the team needs | Recommended |
| 10 | Test assets, defects and traceability | Where tests, results and evidence are kept; how defects are raised, triaged and linked, following the organisation's defect process; how everything is traced to requirements and risks | Recommended |
| 11 | Monitoring, communication and completion | What is measured; who receives status, and how and when; and what completion evidence each release decision gets | Recommended |
| 12 | Estimates, schedule and constraints | Effort estimate and its assumptions; key dates; constraints on people, environments or time | Recommended |
| 13 | Assumptions, dependencies and open questions | What the strategy assumes; what it depends on outside the team; what is not yet known, and who will resolve it | Recommended |

**Writing it.** See [TM-ACT-005](../activities/TM-ACT-005-write-product-test-strategy.md) for the decision prompts. Address risks first, then work out the approach; a strategy that lists test types without tying them to risks hasn't done its job.

**See also.** [TM-CHK-002](TM-CHK-002-product-test-strategy-review.md), [TM-AC-005](../acceptance-criteria/TM-AC-005-strategy-required-sections-or-tailoring.md), [TM-AC-006](../acceptance-criteria/TM-AC-006-strategy-risk-section-complete.md), [TM-PRAC-005](../practices/TM-PRAC-005-light-current-test-documentation.md)
