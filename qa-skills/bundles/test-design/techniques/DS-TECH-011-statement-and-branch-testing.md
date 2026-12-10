---
type: technique
id: DS-TECH-011
title: Statement and branch testing
bundle: test-design
layer: baseline
status: draft
obligation: recommended
confidence: high
sources:
- id: DS-SRC-006
  reference: 4.3.1 Statement Testing and Statement Coverage; 4.3.2 Branch Testing and Branch Coverage; 4.3.3 The Value of White-box Testing
- id: DS-SRC-005
  reference: 5.3.1 Statement testing; 5.3.2 Branch testing; 5.3.3 Decision testing; 5.3.4 Branch condition testing; 5.3.5 Branch condition combination testing; 5.3.6 Modified condition/decision coverage (MCDC) testing; 5.3.7 Data flow testing
related:
- DS-RULE-007
---

# Statement and branch testing

**Category.** Structure-based (white-box).

**Model.** The code itself.

**Coverage items.**

- **Statement coverage:** executable statements exercised ÷ executable statements.
- **Branch coverage:** branches (each outcome of each decision, and unconditional jumps) exercised ÷ branches. Full branch coverage implies full statement coverage, not the reverse.

**Stronger structural criteria** for high-risk or safety-related code, in increasing strength: decision coverage; branch condition coverage (each condition true and false); branch condition combination coverage; modified condition/decision coverage (MC/DC: each condition shown to affect the decision on its own); and data flow coverage (paths from where a variable is set to where it is used). Choose them in the strategy, by risk.

**Where it lives.** Written as unit and component tests in code, measured with coverage tools in the pipeline. It isn't expressed in Gherkin or behaviour scenarios, and a passing scenario suite says nothing about structural coverage.

**Value and limits.** Shows what code no test has exercised. It can't find requirements that were never implemented, so it complements black-box techniques and never replaces them ([DS-RULE-007](../rules/DS-RULE-007-coverage-claims-name-criterion.md)).
