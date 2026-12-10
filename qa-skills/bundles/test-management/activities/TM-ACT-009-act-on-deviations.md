---
type: activity
id: TM-ACT-009
title: 'Act on deviations: replan, escalate or accept'
bundle: test-management
layer: baseline
status: draft
obligation: mandatory
confidence: medium
sources:
- id: TM-SRC-003
  reference: 7.3.4 Activities and tasks (test monitoring and control)
- id: TM-SRC-008
  reference: 5.3 Test monitoring, test control and test completion
related:
- TM-PROC-003
- TM-ACT-008
---

# Act on deviations: replan, escalate or accept

**Who.** The test lead decides within their authority; the product owner, risk owners or the organisation's approvers decide beyond it.

**When.** As soon as monitoring shows a deviation ([TM-ACT-008](TM-ACT-008-monitor-test-progress-and-quality.md)).

**What.** Choose and record one of:

- **Act within the team:** reprioritise testing towards the highest risks, swarm on blocked work, limit new work until testing catches up, or add automation where repetition is the bottleneck.
- **Replan:** change the release test plan, or the strategy if its assumptions no longer hold, and tell the people affected.
- **Escalate:** where the deviation threatens a release decision or needs resources the team doesn't control.
- **Accept:** where a risk will be carried into release, have the risk owner accept it and record who, why and until when.

**Output.** A recorded decision for each significant deviation, and an updated plan where needed.
