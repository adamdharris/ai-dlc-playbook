---
type: template
id: DS-TMPL-001
title: Test charter and session sheet
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-007
  reference: 3.4.1 Test Charters Supporting Session-Based Testing
- id: DS-SRC-006
  reference: 4.4.2 Exploratory Testing
related:
- DS-PROC-003
- DS-ACT-008
- DS-METRIC-001
---

# Test charter and session sheet

Complete A and B beforehand, C while testing, then D and E when the session ends. Where a lighter approach suits, simplify the sheet and record why in part E.

**A. Session**

| Field | Entry |
|---|---|
| Session ID, tester, date | |
| Product and version tested | |
| Session type | Survey / analysis / deep coverage |
| Purpose | Work item testing / regression / acceptance / defect retest / other |

**B. Charter**

| Field | Entry |
|---|---|
| Mission | Explore *target* with *resources* to discover *information* |
| Scope | Areas, features or risks in and out of scope; techniques or test ideas to use |
| Setup | What must be in place before starting: environment, data, accounts |
| Priority | From the related work item or risk, with its reference |
| References | Work items, risk IDs, specifications, previous defects |
| Limits | What the product must never do; known constraints |
| Time-box | Usually 60 to 120 minutes |

**C. Log**

Start and finish times. **Testing notes:** what was tested, how, and observations. **Issues:** one line per problem, with the defect reference once raised. **Questions and new test ideas.**

**D. Measures** (minutes): set-up, test design and execution, investigation and reporting, total ([DS-METRIC-001](../metrics/DS-METRIC-001-exploratory-session-measures.md)).

**E. Debrief**

| Prompt | Notes |
|---|---|
| What happened? | |
| What was achieved? | |
| What got in the way? | |
| What still needs doing? | |
| How do you feel about the testing? | |
| Reason for a lighter approach, if used | |
