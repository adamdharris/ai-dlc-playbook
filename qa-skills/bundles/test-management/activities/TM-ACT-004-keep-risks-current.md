---
type: activity
id: TM-ACT-004
title: Keep risks current as work is refined
bundle: test-management
layer: baseline
status: draft
obligation: recommended
confidence: medium
sources:
- id: TM-SRC-010
  reference: 2.2 Process Area 2.2 Test Planning
- id: TM-SRC-008
  reference: 5.1.2 Tester's contribution to iteration and release planning
- id: TM-SRC-001
  reference: —
related:
- TM-PROC-001
- TM-ACT-002
- TM-ACT-003
- TM-RULE-006
---

# Keep risks current as work is refined

**Who.** Testers and the product owner during refinement; the test lead keeps the register in order.

**When.** Whenever work items are refined, and whenever a defect, incident or change suggests a risk has changed.

**What.**

- When a work item is refined, ask which registered risks it touches and whether it adds a new one. Record the risk IDs on the work item, so its tests can be traced to them.
- Add new risks to the register and rate them ([TM-ACT-003](TM-ACT-003-analyse-risks-owners-treatment.md)).
- Revisit a rating when evidence changes it: a cluster of defects in one area, a production incident, a new integration, or a control proven to work.
- Close or retire risks that no longer apply, with the reason.

**Why.** A register written once at the start goes stale. In continuous delivery, refinement is where most new risk appears and where it is cheapest to address.

**Output.** A current register; work items carrying the risk IDs they address.

**See also.** [TM-RULE-006](../rules/TM-RULE-006-test-work-traceable.md)
