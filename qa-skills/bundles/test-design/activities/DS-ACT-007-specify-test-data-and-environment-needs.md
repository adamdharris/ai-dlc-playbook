---
type: activity
id: DS-ACT-007
title: Specify test data and environment needs
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-007
  reference: 1.3.3 Test Environment Requirements; 1.3.5 Test Data Requirements
- id: DS-SRC-004
  reference: 8.5 Test data requirements; 8.6 Test environment requirements
- id: DS-SRC-002
  reference: 4.4.12 Test environments; 4.4.13 Test data management
related:
- DS-ACT-005
- DS-PROC-001
---

# Specify test data and environment needs

**Who.** The tester, with whoever provides environments and data.

**Test data.** For each set of test cases, state what data is needed and consider:

- how closely it must resemble production, and whether synthetic data covers the patterns and outliers that matter;
- protection of personal and sensitive data (pseudonymised or anonymised, as the organisation's policy requires);
- the data needed for each coverage item, including invalid data for negative tests;
- dependencies, time-sensitive values and data that ages;
- how it is set up, reset and disposed of, and kept separate from the test steps.

**Test environment.** State the items needed (software, services, interfaces, data, tools), who provides each, when and for how long, and how far each differs from production. Where a dependency isn't available, consider a stub or simulated service.

**Output.** Data and environment needs, recorded with the tests or in the release test plan, early enough to be provided.
