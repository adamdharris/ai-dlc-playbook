---
type: decision
id: TM-DEC-002
title: Organisation-specific values are read from the organisation layer
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: TM-SRC-001
  reference: —
related:
- TM-DEC-003
---

# Organisation-specific values are read from the organisation layer

**Decision.** The baseline never fixes a value that differs between organisations. Where a concept needs one, it names it ("the organisation's risk matrix") and the organisation records the value as a decision in its organisation layer. The values the baseline reads are:

| Value | Used by |
|---|---|
| Risk matrix: likelihood and consequence levels, and the ratings they give | [TM-PROC-001](../process/TM-PROC-001-product-risk-assessment-for-testing.md), [TM-ACT-001](../activities/TM-ACT-001-set-up-product-risk-register.md) |
| Which ratings are the top bands that drive the test approach | [TM-DEC-003](TM-DEC-003-top-bands-defined-by-organisation.md) |
| Delivery process and its decision points (for example the checkpoints at which work is approved to proceed or release) | [TM-PROC-002](../process/TM-PROC-002-test-strategy-and-planning.md), [TM-PROC-004](../process/TM-PROC-004-test-completion-and-release-evidence.md) |
| Product risk tiers and how testing is tailored for each | [TM-ACT-005](../activities/TM-ACT-005-write-product-test-strategy.md) |
| Roles, and who approves each output | [TM-ACT-006](../activities/TM-ACT-006-agree-product-test-strategy.md) |
| Work tracking, test management and source control tools | [TM-ACT-007](../activities/TM-ACT-007-plan-release-testing.md), [TM-ACT-010](../activities/TM-ACT-010-report-test-status.md) |
| Reporting audiences and how often they're reported to | [TM-ACT-010](../activities/TM-ACT-010-report-test-status.md) |

**Why.** A risk scale, a set of approvers or a reporting cadence copied from another organisation looks authoritative but is wrong. Keeping these values in one place lets an organisation adopt the baseline without editing it.
