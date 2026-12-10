---
type: process
id: DS-PROC-002
title: Collaborative test design in continuous flow
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-006
  reference: 4.5.1 Collaborative User Story Writing; 4.5.2 Acceptance Criteria; 4.5.3 Acceptance Test-driven Development (ATDD); 1.5.2 Whole Team Approach; 2.1.5 Shift-Left Approach
- id: DS-SRC-010
  reference: TMMi in the Agile World 2.4 Process Area 2.4 Test Design and Execution
related:
- DS-ACT-006
- DS-ROLE-002
- DS-PRAC-001
- DS-PROC-001
---

# Collaborative test design in continuous flow

**Purpose.** Design tests while work is being refined, together with the people who define and build it, so that tests clarify what is wanted before it is built.

**Flow for each work item.**

1. **Refine together.** The product owner or business representative, a developer and a tester discuss the work item. The tester asks how it could fail and what should happen at the edges ([DS-ROLE-002](../roles/DS-ROLE-002-whole-team.md)).
2. **Agree acceptance criteria** that are specific and testable ([DS-ACT-006](../activities/DS-ACT-006-write-and-review-acceptance-criteria.md)). Where the team uses Gherkin, the criteria can be written as scenarios.
3. **Derive the tests** from the acceptance criteria with test techniques ([DS-PROC-001](DS-PROC-001-test-analysis-and-design.md)), and record which risks the item touches.
4. **Build and test together.** Automated tests are written alongside the code; the tester explores the change as it takes shape ([DS-PROC-003](DS-PROC-003-session-based-exploratory-testing.md)).
5. **Done** when the agreed tests pass and their evidence is recorded.

**Main inputs.** Acceptance criteria are the primary test basis. Others include the product's existing behaviour and quality characteristics, the architecture and design, user profiles, and defects found before.

**Why.** Tests agreed before work starts catch misunderstandings when they are cheapest to fix, and make "done" checkable.
