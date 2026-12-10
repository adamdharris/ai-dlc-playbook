---
type: activity
id: TM-ACT-011
title: Prepare test completion evidence for a release decision
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-002
  reference: 3.87 test completion report; 4.3.2.3.4 Test completion report
- id: TM-SRC-004
  reference: 7.4 Test completion report
- id: TM-SRC-003
  reference: 7.4 Test completion process
related:
- TM-PROC-004
- TM-ACT-007
- TM-GLOSS-008
- TM-TMPL-005
- TM-CTRL-003
- TM-AC-007
---

# Prepare test completion evidence for a release decision

**Who.** The test lead.

**When.** Before each release decision.

**What.** Assemble the completion evidence ([TM-GLOSS-008](../glossary/TM-GLOSS-008-test-completion-evidence.md)) for the release:

- the scope tested, and anything planned that wasn't tested, with the reason;
- results against each exit criterion in the release test plan;
- coverage of the release's requirements and of its risks, especially top-band risks;
- open defects by severity, and any that have been accepted, with who accepted them;
- residual risks, and who accepted each one;
- anything that blocked or limited testing;
- the versions tested: product, configuration, data and test assets;
- where a test level or type was managed separately, a summary of its own completion evidence;
- the testing recommendation: ready, ready with conditions, or not ready.

Completion also records the test deliverables, the test assets kept for reuse and the lessons learned ([TM-PROC-004](../process/TM-PROC-004-test-completion-and-release-evidence.md)).

Fix the evidence when the decision is requested. If anything changes afterwards, re-verify and record a new version, so the decision is always made on what was reviewed.

**Output.** Completion evidence for the release decision, retained with the release record.

**See also.** [TM-TMPL-005](../templates/TM-TMPL-005-test-completion-summary.md), [TM-CTRL-003](../controls/TM-CTRL-003-frozen-completion-evidence.md), [TM-AC-007](../acceptance-criteria/TM-AC-007-test-work-traceable.md)
