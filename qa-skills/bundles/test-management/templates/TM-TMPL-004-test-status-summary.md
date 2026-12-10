---
type: template
id: TM-TMPL-004
title: Test status summary
bundle: test-management
layer: baseline
status: draft
obligation: recommended
confidence: medium
sources:
- id: TM-SRC-004
  reference: 7.3 Test status report; Annex F (example test status report)
- id: TM-SRC-007
  reference: 2.1.3 Test Reporting
related:
- TM-ACT-010
- TM-PRAC-004
---

# Test status summary

A short summary of test status for audiences who don't read the live dashboards ([TM-ACT-010](../activities/TM-ACT-010-report-test-status.md)). It links to the dashboards for detail rather than copying them.

| Section | Content |
|---|---|
| Status | On track, at risk or off track for the next decision point, in one line |
| Period | The date or period it covers |
| Progress | Against the release test plan: tested, passing, failing, not yet run |
| Quality | Open defects by severity and age; top-band risks with and without evidence |
| Flow | Items in testing, their age, throughput ([TM-PRAC-004](../practices/TM-PRAC-004-flow-measures-for-testing.md)) |
| Blockers | What is blocking testing, and the action being taken |
| New and changed risks | Since the last summary |
| Next | Testing planned before the next summary or decision point |
| Decisions needed | What the reader needs to decide or do |
