---
type: activity
id: TM-ACT-010
title: Report test status
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-002
  reference: 4.3.2.3.3 Test status report; 4.6 Communication and reporting
- id: TM-SRC-004
  reference: 7.3 Test status report
- id: TM-SRC-008
  reference: 5.3.2 Purpose, content and audience for test reports; 5.3.3 Communicating the status of testing
- id: TM-SRC-007
  reference: 2.1.3 Test Reporting
related:
- TM-PROC-003
- TM-ACT-008
- TM-TMPL-004
- TM-RULE-008
---

# Report test status

**Who.** The test lead.

**What.** Give each audience the status it needs, in the form it uses:

| Audience | Typically needs |
|---|---|
| Delivery team | Live board and pipeline status: what's blocked, failing or waiting |
| Product owner | Progress against the release scope; open defects by severity; risks without evidence |
| Decision makers | Whether the product is on track for its next decision point, the top risks, and decisions needed |

A status report, however it's delivered, covers: the period or point in time; progress against plan; the quality picture (results, defects, risk coverage); blockers and deviations, with the actions taken; new or changed risks; the testing planned next; and the decisions or help needed.

**In continuous flow.** Most status is read from live dashboards rather than written up. A written summary is kept for audiences that meet on a cadence or at decision points, and it links to the live data rather than copying it.

**Output.** Status available to every audience when they need it.

**Organisation values.** The audiences, how often each is reported to, and the dashboards used.

**See also.** [TM-TMPL-004](../templates/TM-TMPL-004-test-status-summary.md), [TM-RULE-008](../rules/TM-RULE-008-status-visible-completion-evidence.md)
