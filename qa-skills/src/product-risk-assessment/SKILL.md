---
name: product-risk-assessment
description: Product risk assessment in the product risk register. Use to prepare or run a product risk workshop, including a tailored set of risk questions for a product; identify product and AI risks with cause and consequence; propose ratings, owners and treatments; check a risk register for completeness and consistency; or update the risk register when a Jira story is refined or a defect, incident or change shifts a risk.
---

# Product risk assessment

## First, pick the branch

- *Prepare and run a risk workshop*: planning a risk session or its questions.
- *Identify product risks*: a product, capability or session notes to turn into risks.
- *Analyse risks*: risks that need ratings, owners, treatments or test responses.
- *Check a risk register*: a risk register or extract to check.
- *Keep risks current*: a story, defect, incident or change that may add, change or retire a risk.

A request can span branches (identify then analyse); run them in that order.

**Where risk assessment sits in the delivery process**: indicative risks and tier at the start; complete before the product test strategy is agreed, with any security, privacy or AI impact assessments as inputs; kept current through refinement; reviewed before release readiness. The risk owner writes the register with the product team; the Product Owner is accountable.

**When the organisation's register differs from the baseline register** (TM-TMPL-002), follow the organisation layer. Common differences to look for:

- the category column holds an AI risk category from the organisation's AI risk catalogue, and there is no quality characteristic column;
- the register has no record of who accepted a risk and why, because acceptances are recorded at release decisions;
- each risk links to its controls, tests and evidence through a coverage matrix;
- top-band risks are also raised in a RAID log, with the RAID ID in the register.

Project risks (schedule, people, environments, suppliers) go to the project RAID log, not the product risk register.

Read [references/register-fields.md](references/register-fields.md) (TM-TMPL-002) when you set up a register, draft register rows, or check a register: it lists every field a product risk register should hold.

Use the lightest approach that gives the strategy agreement and release readiness approvers the confidence they need (TM-PRAC-001).

## Prepare and run a risk workshop

**Inputs.** A description of the product (purpose, users, architecture, integrations, data); the delivery context (new build, migration, change to a live product); where it is in the change and release process; and any security, privacy or AI impact assessments already done. Ask for what's missing.

1. **Session plan** (TM-HEUR-001, heuristic).
   - Small product: business and technical people together. Large or complex: separate sessions, then merge the results.
   - Participants: Product Owner, business representatives, architects, developers, tester, risk owner, and a Content owner / SME where content matters (TM-ACT-002).
   - About two hours at most, one purpose per session (identify, or analyse). As many sessions as the product needs.
   - Plan one-to-one follow-up with people who said little, and to confirm each risk says what its author meant.
2. **Question subset** (TM-AT-003). Draw questions from [references/question-set.md](references/question-set.md) (TM-CHK-001); read it for every workshop.
   - Group questions by quality characteristic. Give every characteristic a note: included and why, or left out and why.
   - Put first the characteristics the product description makes plainly relevant.
   - Where the description is silent about a characteristic, include it. Missing information is not missing risk.
   - Use the questions as written. Put any new question in a separate list marked "suggested".
   - For an AI product, keep the whole set, including the AI rows. Use the organisation's AI risk catalogue, if it has one, alongside it for AI-specific risks. The catalogue isn't in this skill: ask the user for it, and list only entries they supply.
3. After the session, run *Identify product risks* on the notes.

**Output.** The session plan (purpose, participants, length, follow-ups); the question pack with its include/leave-out notes; the suggested-questions list.

**Stop and ask** when:
- the description is too thin to justify leaving any characteristic out;
- the product looks safety-critical, regulated or AI-based and the user wants a reduced set.

**Human approval.** The session facilitator chooses which questions are used.

**Done when** every characteristic and AI row in the question set is included or left out with a reason, and every new or reworded question is in the "suggested" list.

## Identify product risks

**Inputs.** Product description, workshop notes or a story set; for an AI product, the organisation's AI risk catalogue, if any.

1. Work through every quality characteristic in [references/question-set.md](references/question-set.md) (TM-PRAC-002, TM-ACT-002). For an AI product, add the AI rows and the societal and ethical risks to the people affected.
2. For each risk, write (TM-AC-001):
   - a one-sentence description;
   - its **cause**: what could make it happen;
   - its **consequence**: what the business or its users would suffer;
   - the affected part: component, feature or integration, and affected users.
3. **AI part of the system** (TM-PROC-001, TM-ACT-002). Allocate each AI risk to where it arises: processes (including human oversight), AI functions, model, data (training, tuning, grounding, test, production) or outputs and what they connect to. Note the test level or type this points to, such as data quality testing for data risks.
4. **Classification for the risk register.** Give each risk the category the register uses, such as a quality characteristic or an AI risk category. If the register has no quality characteristic column, record the characteristic in a note, so characteristic coverage can be checked later. This placement is a proposal; say so.
5. Failing to meet stakeholder requirements is a product risk. Include it as a risk (TM-PROC-001).
6. **Project risks** you come across go on a separate list for the project RAID log.

**Output.** A draft risk table: ID (blank or proposed), description, AI risk category, characteristic note, cause, consequence, affected part, AI part of system. Then the project-risk list. Then the characteristics with no risks, each with a reason.

**Done when** every risk has a non-empty cause and consequence, every characteristic has a risk or a reason for having none, and project risks are separated out. Then the register is circulated for review, and each contributor confirms their risk's wording (TM-ACT-002).

## Analyse risks

**Inputs.** The identified risks; the risk matrix (including which likelihood and consequence give which rating); the names of the Product Owner and Project Manager. The matrix cells aren't in this skill: ask for the matrix before proposing a rating.

1. **Proposed rating** (TM-RULE-001, TM-ACT-003). For each risk, propose a likelihood and consequence on the matrix scale, the rating they give, and one line of reasoning.
   - Base likelihood on the quality of the requirements, the team's capability, the system's complexity and the history of similar work.
   - Label every rating "proposed". The people who know the business and the technology rate risks; the Product Owner, as risk owner, confirms (TM-ROLE-004).
   - Mark it **inherent** unless the risk register's coverage matrix shows evidenced controls (TM-GLOSS-004).
2. **Realism check** (TM-HEUR-002, heuristic). If most risks land in High or Extreme, say so, and prompt the team to ask what would actually happen and to compare risks with each other. Set no quota per band.
3. **Owner** (TM-RULE-002). Propose the Product Owner as owner of product risks; the user names the person. The owner is never the project manager or delivery lead (TM-ROLE-003): they manage the delivery, not the business consequence. Facilitating or identifying a risk doesn't make someone its owner.
4. **Treatment** (TM-ACT-003). Propose one: test, other control, transfer or accept.
   - **Test**: give the test response: test levels, test types and depth. For AI risks, start from the typical responses in the question set. The coverage expected for the rating is the floor.
   - **Other control** needing delivery work, such as a design change: pass it to the Project Manager.
   - **Accept**: record the acceptance where the organisation's release decision records it, by the approvers it names. Note the risk for that record.
   - Note where one treatment creates or raises another risk, such as deeper testing adding schedule risk (TM-PROC-001).
5. **High and Extreme.** If the organisation raises top-band risks in a RAID log, flag each for raising there, with the RAID ID in the register. These risks drive the product test strategy, highest first (TM-RULE-003); that section is written with the test-strategy skill.

**Output.** One row per risk with the items above, then the High and Extreme risks highest first with their RAID status where a RAID log is used, then the decisions a person must make, each with its role.

**Done when** every risk has a rating on the risk register scale marked proposed, an owner role that isn't the Project Manager, a treatment, and a test response where the treatment is test; and every High and Extreme risk is flagged for RAID where a RAID log is used.

## Check a risk register

**Inputs.** The risk register (plus the coverage matrix if available); the risk matrix and its version; the Project Manager's name. Ask for any that's missing.

1. Check every row against every item below (TM-AT-006). Treat differences of case and spacing in rating values as equal.
   - **Cause and consequence** present and not empty (TM-AC-001).
   - **Owner** present, and not the Project Manager (TM-AC-002). An empty owner cell is empty; it doesn't inherit the owner above.
   - **Matrix** named with its version; every likelihood, consequence and rating value is on it; the rating follows from likelihood and consequence (TM-AC-003). Report an invalid value exactly as recorded.
   - **Inherent or residual** stated, and a residual rating has evidenced controls in the coverage matrix (TM-GLOSS-004, TM-DEC-003).
   - **High and Extreme**: a treatment, and a RAID ID where the organisation uses a RAID log.
   - **Coverage matrix**: each risk links to controls, tests or evidence, or is plainly untreated.
   - **Risk IDs** unique (TM-TMPL-002).
   - **Project risks** in the risk register that belong in the project RAID log.
   - **Characteristic coverage**: quality characteristics with no risks and no note saying why. Where the risk register's columns can't show this, report "can't tell from the risk register" rather than "missing".
   - **Accepted risks**: list them for confirmation against the release readiness or Go/No-Go record; the risk register isn't expected to hold the acceptance.
   - **Review record** (TM-CTRL-002, TM-AC-009): a reviewer who isn't the author, with a date before approval. If the organisation names no reviewer role for the register, report who reviewed.
2. If most risks sit in High or Extreme, add the realism observation (TM-HEUR-002). It's an observation, not an exception.
3. Leave every rating, owner and value as the register has it. Your output is the exception list.

**Output.** An exception list: risk ID, check, finding, quoted cell values, concept ID. Then a summary of each check above (met, partly met, not met or not applicable). Then the observations.

**Stop and ask** when:
- the register uses a different matrix from the one supplied, or mixes two scales;
- the risk matrix isn't supplied (you can't check that ratings follow from likelihood and consequence);
- a check needs a residual rating and only an inherent one is recorded (TM-DEC-003);
- the Project Manager's name isn't given (until it is, check only that an owner is present).

**Human approval.** A person reviews every exception.

**Done when** every row has been checked against every item, every exception quotes the cell values it rests on, and no rating, owner or value has been assigned, changed or inferred.

## Keep risks current

**Inputs.** The trigger (a Jira story in refinement, a defect cluster, a production incident, a new integration, a control proven to work, a change to a live product) and the current risk register.

1. For a story, list which risk it touches and whether it adds a new one (TM-ACT-004). Propose the risk IDs for the story: the pull criteria for work in progress can require them.
2. New risk: run *Identify* then *Analyse* for it, with a new ID. IDs are never reused (TM-TMPL-002).
3. Changed evidence: propose a re-rating with the evidence behind it, marked proposed. A proven control can support a residual rating; a defect cluster or incident can raise likelihood. The Product Owner confirms.
4. Risk no longer applies: propose closing it, with the reason.
5. A change that moves a risk into High or Extreme needs a RAID entry where a RAID log is used. Changes before release readiness must reach the risk register, so the readiness record reflects current ratings (TM-PROC-001).
6. For a change to a live product or a re-certification, scope the testing with the release-test-planning skill; this branch updates the risks only.

**Done when** every touched or new risk is listed with its proposed change and reason, and the story has its proposed risk IDs.
