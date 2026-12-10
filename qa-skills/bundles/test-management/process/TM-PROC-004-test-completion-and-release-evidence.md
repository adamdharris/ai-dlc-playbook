---
type: process
id: TM-PROC-004
title: Test completion and release evidence
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-002
  reference: 3.86 test completion process; 4.3.2.3.4 Test completion report; 4.3.6 Process improvement and testing
- id: TM-SRC-003
  reference: 7.4 Test completion process
- id: TM-SRC-004
  reference: 7.4 Test completion report
- id: TM-SRC-008
  reference: 5.3 Test monitoring, test control and test completion
- id: TM-SRC-007
  reference: 1.1.3 Test Completion Activities
related:
- TM-ACT-011
- TM-PROC-003
- TM-GLOSS-008
- TM-TMPL-005
- TM-CTRL-003
- TM-RULE-008
---

# Test completion and release evidence

**Purpose.** Bring together what testing has shown about a release, so that the people deciding whether it goes ahead can decide on evidence. Then tidy up and learn from the testing.

**When.** At each of the organisation's release decisions, and when a product, release or test activity is closed. In continuous delivery this happens for every release, not once at the end of a project.

**Activities.**

1. Prepare the test completion evidence for the release decision ([TM-ACT-011](../activities/TM-ACT-011-prepare-completion-evidence.md), [TM-GLOSS-008](../glossary/TM-GLOSS-008-test-completion-evidence.md)): what was tested, against which criteria, what the results show, which risks remain and which have been accepted.
2. Fix the evidence when the decision is requested, so the decision is made on exactly what was reviewed.
3. Archive or hand over test assets that will be reused, such as regression suites, test data and environment definitions.
4. Release environments and data that are no longer needed.
5. Record lessons learned and feed them into improvement.

**Outputs.** The completion evidence for the release; archived test assets; lessons learned.

**Organisation values.** The release decision points and who decides; where completion evidence is kept and for how long.

**See also.** [TM-TMPL-005](../templates/TM-TMPL-005-test-completion-summary.md), [TM-CTRL-003](../controls/TM-CTRL-003-frozen-completion-evidence.md), [TM-RULE-008](../rules/TM-RULE-008-status-visible-completion-evidence.md)
