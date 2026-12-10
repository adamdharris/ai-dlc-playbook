---
type: control
id: TM-CTRL-003
title: Release decisions use frozen completion evidence
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-002
  reference: 4.3.4 Configuration management and testing
- id: TM-SRC-003
  reference: 7.4 Test completion process
- id: TM-SRC-001
  reference: —
related:
- TM-ACT-011
- TM-PROC-004
---

# Release decisions use frozen completion evidence

When a release decision is requested, the completion evidence for it is fixed: given a version and kept unchanged. The decision is made on that version. If anything changes afterwards (a new build, a further fix, a changed result), the change is re-verified and a new version of the evidence is produced before the decision proceeds.

**Why.** Evidence that changes after people have reviewed it can't show what the decision was based on, which undermines both the decision and any later audit.

**Evaluation.** Each release decision record refers to a specific version of the completion evidence, created before the decision.
