---
type: heuristic
id: DS-HEUR-004
title: Exploratory coverage is unknown unless recorded
bundle: test-design
layer: baseline
status: draft
obligation: heuristic
confidence: medium
sources:
- id: DS-SRC-007
  reference: 3.4.1 Test Charters Supporting Session-Based Testing
- id: DS-SRC-001
  reference: —
related:
- DS-RULE-008
- DS-METRIC-001
---

# Exploratory coverage is unknown unless recorded

Exploratory testing finds things scripted tests don't, but the less is known about the product, the more is missed. Where it is the main testing of a high-risk area, treat its coverage as unknown unless session records show what was covered. Don't report exploratory effort as if it were systematic coverage.
