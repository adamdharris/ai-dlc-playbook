---
type: rule
id: DS-RULE-007
title: Coverage claims name their criterion and sit beside requirements coverage
bundle: test-design
layer: baseline
status: draft
obligation: mandatory
confidence: high
sources:
- id: DS-SRC-006
  reference: 4.1 Test Techniques Overview
- id: DS-SRC-005
  reference: clause 6 Test coverage measurement
- id: DS-SRC-001
  reference: —
- id: DS-SRC-011
  reference: 6.3.4.3 Model performance testing; 6.4.4.1 Specification-based test coverage measures for AI models
related:
- DS-METRIC-002
- DS-AC-005
- DS-AT-007
---

# Coverage claims name their criterion and sit beside requirements coverage

Any coverage figure states the technique and criterion it measures (for example "3-value boundary coverage of the payment amount: 100%"), and is reported alongside requirements or acceptance-criteria coverage, never instead of it. State-transition coverage is claimed only against a state model; structural coverage only from code coverage tools.

**Non-deterministic and AI outputs.** Where results vary from run to run or are judged statistically, report the pass rate or correctness measure **with the number of cases and a confidence interval** (for example "accuracy 89% ± 7% at 95% confidence, n = 120"). Fewer than about 30 cases rarely supports a meaningful figure.

**Why.** Technique coverage only measures the model the tester built. Testing every boundary of the wrong fields still reports 100%.

**Evaluation.** Deterministic: each reported coverage figure names its criterion, and requirements coverage is reported with it.
