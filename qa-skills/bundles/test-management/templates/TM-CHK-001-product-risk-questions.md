---
type: checklist
id: TM-CHK-001
title: Product risk questions by quality characteristic
bundle: test-management
layer: baseline
status: draft
obligation: recommended
confidence: medium
sources:
- id: TM-SRC-005
  reference: 3.1 to 3.9 (characteristics and subcharacteristics); 4.1 Product quality model structure
- id: TM-SRC-006
  reference: 5.2 to 5.7; 6.2; 6.3
- id: TM-SRC-013
  reference: clauses 6 to 18 (summarised)
- id: TM-SRC-002
  reference: 4.2.2.2 Risk management process
- id: TM-SRC-014
  reference: Annex D Table D.1 (example risks and treatments)
related:
- TM-ACT-002
- TM-PRAC-002
- TM-AT-003
---

# Product risk questions by quality characteristic

Prompts for risk identification ([TM-ACT-002](../activities/TM-ACT-002-identify-product-risks.md)), organised by the product quality characteristics. They are starting points, summarised in this bundle's own words; the standards themselves are the complete reference.

**Product quality characteristics**

| Characteristic | Subcharacteristics | Ask |
|---|---|---|
| Functional suitability | Functional completeness, correctness, appropriateness | What could the product get wrong, leave out, or do in a way that doesn't help the user's task? Which wrong outputs would do most harm? |
| Performance efficiency | Time behaviour, resource utilization, capacity | Where would slow responses, timeouts or running out of capacity hurt? What happens at peak load or with large data? |
| Compatibility | Co-existence, interoperability | Which other systems does it exchange data with or share resources with? What happens when one of them changes or fails? |
| Interaction capability | Appropriateness recognizability, learnability, operability, user error protection, user engagement, inclusivity, user assistance, self-descriptiveness | Could users misunderstand it, make mistakes it doesn't catch, or be unable to use it, including people using assistive technology? |
| Reliability | Faultlessness, availability, fault tolerance, recoverability | Which components are new or immature? What happens when a dependency fails, and how quickly can service be restored? |
| Security | Confidentiality, integrity, non-repudiation, accountability, authenticity, resistance | Could data be exposed or altered? Can actions be traced to who did them? How could it be attacked? |
| Maintainability | Modularity, reusability, analysability, modifiability, testability | Will changes be risky or slow? Can defects be diagnosed? Can it be tested automatically? |
| Flexibility | Adaptability, scalability, installability, replaceability | Will it cope with growth, new environments, upgrades or replacement of components? |
| Safety | Operational constraint, risk identification, fail safe, hazard warning, safe integration | Could a failure endanger people, property or the environment? Does it fail safely and warn when it should? |

**Additional questions for AI systems**

The last column gives typical test responses: the test types and test levels that commonly treat such a risk. They are prompts for the test strategy, not a complete list.

| Area | Ask | Typical test response |
|---|---|---|
| Functional correctness (modified for AI) | How often can outputs be wrong, and how is "correct enough" measured? Which errors matter most? | Model performance testing against acceptance criteria, with confidence intervals; model and system testing |
| Functional adaptability | If the system learns, is retrained or its model is replaced, could its behaviour drift? How would anyone notice? | Robustness testing; drift testing; continuous testing in production |
| Robustness | How does it behave with unusual, noisy, out-of-scope or adversarial inputs? | Robustness and fuzz testing; adversarial testing; performance efficiency testing |
| User controllability | Can users understand it well enough to correct, override or stop it when it is wrong? | Usability testing; system and acceptance testing |
| Transparency | Can users and operators tell what it did and why, and see its sources or confidence? Is enough logged to diagnose faults and audit it? | Requirements-based testing of logging and displays; explainability testing; model documentation review |
| Intervenability | Can a person step in to stop or correct it before harm is done? | Safety testing; integration, system and acceptance testing |
| Data quality | Is the data used to build, tune or ground it current, representative, sufficient, consistent and from trusted sources? | Data quality testing: provenance, representativeness, sufficiency and dataset constraint testing |
| Societal and ethical risk | Could it treat some groups unfairly, mislead people, or affect their rights? | Unwanted bias testing; data representativeness testing; model performance compared across groups; monitoring in production |
| Privacy and security | Could it reveal personal or confidential data it was built or grounded on? Could it be manipulated, poisoned or have its constraints bypassed? | Privacy and security testing; adversarial testing, including prompt injection; data provenance testing |
| Accountability | Does it support the governance needed to use it responsibly, such as approvals, records and human review? | Requirements-based testing; acceptance testing |
| Trust | Could users trust it more, or less, than its accuracy justifies? | Explainability testing; usability testing |
| Context completeness | Will it be used in situations, or by users, it wasn't designed or evaluated for? | Data representativeness testing; scenario-based testing of edge contexts |

For each risk found, record its cause and consequence in the register ([TM-TMPL-002](TM-TMPL-002-product-risk-register.md)).
