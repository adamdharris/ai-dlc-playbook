---
type: checklist
id: TM-CHK-002
title: Product test strategy review checklist
bundle: test-management
layer: baseline
status: draft
obligation: recommended
confidence: medium
sources:
- id: TM-SRC-004
  reference: 7.2 Test plan; 4.1.3 Tailored conformance
- id: TM-SRC-002
  reference: 4.2.7 Test strategy contents
related:
- TM-TMPL-001
- TM-AT-001
- TM-AC-005
---

# Product test strategy review checklist

Used by the independent reviewer before a product test strategy is approved ([TM-CTRL-002](../controls/TM-CTRL-002-independent-review-before-agreement.md)), and by [TM-AT-001](../agent-tasks/TM-AT-001-strategy-conformance-checker.md). Record each row as met, partly met, not met or not applicable, with a note.

| # | Check | Type |
|---|---|---|
| 1 | Every required section of the template ([TM-TMPL-001](TM-TMPL-001-product-test-strategy.md)) is present, or its absence is recorded as tailoring | Required |
| 2 | Every top-band risk in the register appears, highest-rated first, with a test response | Required |
| 3 | The approach (levels, types, techniques, static testing, automation, independence) is in proportion to the risks | Required, judgement |
| 4 | Retesting and regression scoping are stated | Required |
| 5 | Entry, exit and completion criteria can each be answered yes or no | Required |
| 6 | Suspension and resumption conditions are stated | Required |
| 7 | Environments and data are identified, with differences from production and data protection stated | Required |
| 8 | The strategy agrees with the organisation test strategy, or the differences are recorded as tailoring with reason and approver | Required |
| 9 | Release-level testing (system, acceptance, security, performance) is planned where the risks call for it | Recommended |
| 10 | Roles, reviewers and approvers are named | Recommended |
| 11 | Monitoring, reporting and completion evidence are described | Recommended |
| 12 | Estimates state their assumptions | Recommended |
| 13 | Assumptions, dependencies and open questions each have an owner | Recommended |
| 14 | No placeholders or leftover content ([TM-AC-008](../acceptance-criteria/TM-AC-008-no-placeholders-or-leftover-content.md)) | Required |
