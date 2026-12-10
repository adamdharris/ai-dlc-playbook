---
name: test-strategy
description: Product test strategy. Use to write or update a strategy before it is agreed; review a strategy for conformance against the review checklist; check its tailoring records; scan a strategy, plan or register for placeholders and leftover content before it's shared; or draft or check the organisation test strategy.
---

# Test strategy

## First, identify the document

Decide what a document is from its content, not its title (TM-HEUR-004):

- risks and approach make a strategy;
- scope, schedule and environments for one release make a release test plan;
- results and a recommendation make a completion summary.

If it's ambiguous, ask.

The three levels must agree (TM-RULE-004): the organisation test strategy, then the product test strategy, then the release test plan. A difference that isn't recorded as tailoring is a finding.

Read the **Organisation values** in the agent instructions for the risk bands, the expected coverage, the roles, and where strategies live. Where the organisation layer of a bundle covers a step, follow it.

## Write or update a product test strategy

**Inputs.** The product's purpose and context; its product risk register, or at least its top-band risks; the organisation test strategy; and the current strategy when updating. A strategy starts from its risks, so ask for the register if it's missing.

1. Use the 13 sections in [references/template.md](references/template.md). Sections 1–7 are required.
2. **Section 4, risks addressed.** List every top-band risk from the register, highest-rated first (TM-DEC-003). Give each a test response: the test levels, test types and depth of testing. State whether the ratings are inherent or residual (TM-RULE-003). Treat the coverage the organisation expects for each rating as the floor. You draft the responses; whether a response is enough is the Test Lead's call (TM-ROLE-001).
3. **Sections 5–7: approach, criteria, environments.** Work through the decision prompts in [references/writing-prompts.md](references/writing-prompts.md).
   - Include static testing, independence and how regression is scoped.
   - For an AI product, include data quality testing and model testing ([references/ai-test-levels.md](references/ai-test-levels.md)). Say where their design is held.
4. **Section 6, criteria.** Write entry, exit and completion criteria as explicit policies that can each be answered yes or no (TM-RULE-009). Map them to the pull criteria for work in progress, the Definition of Done, the required pipeline checks and the checkpoint criteria.
5. **Tailoring.** For each required section that is left out or changed, record the reason and the approver (TM-RULE-005). You may propose the reason; leave the approver for the user to name.
6. **The organisation's strategy page.** If the organisation keeps product strategies on a page with its own headings, check that the page asks for every item the template requires. Add the missing items, or note that the organisation test strategy already covers them for every product.
7. Keep the strategy to two to four pages. Link to the risk register, the test management tool and the pipeline rather than copying from them.
8. Run the review below on your own draft.

**Done when** every required section has real content or a tailoring record, every top-band risk has a test response, and every decision left to a person is listed with the role that owns it.

## Review a product test strategy for conformance

**Inputs.** The draft strategy, plus the organisation test strategy and the risk register if available.

1. **Checklist.** Apply every row of [references/review-checklist.md](references/review-checklist.md) (TM-CHK-002, TM-AT-001, TM-AC-005). Give each row a result (met, partly met, not met or not applicable) with the quoted text that supports it.
   - Judge content, not headings: a heading over placeholder text is not met.
   - A section under a different heading counts when it plainly covers the same content.
   - Mark a row not applicable only when it plainly doesn't apply, and say why.
   - Add no rows of your own.
2. **Tailoring** (TM-AT-002). For every required item that is left out or changed, find its tailoring record and mark it recorded (reason and approver found, in the strategy or a record it links to) or not recorded.
   - A missing section with no record is a finding. Never assume it was tailored deliberately.
   - A reason without a named approver is not recorded, and a passing remark is not a record.
   - Whether a reason is good enough is a person's judgement.
3. **Risk section** (TM-AC-006). Each risk records:
   - its rating on the organisation's risk matrix;
   - its treatment: test, other control, transfer or accept;
   - the actions taken;
   - for an accepted risk, who decided and why.

   Product risks and project risks are kept apart; project risks belong in the project's risk or RAID log.
4. **Placeholders and leftover content** (TM-AC-008, TM-AT-004).
   - Scan the whole document, including tables, headers, footers and captions.
   - Look for `[TO FILL]`, `<...>`, `TBC`, `[CONFIRM]`, instructions left from the template, and names belonging to another product, project or organisation. Ask the user for any names that must not appear.
   - Report the location and matched text. Leave the content unchanged.
   - Where a flagged name might be a legitimate reference, such as a cited source, ask.
5. **Review and approval record** (TM-AC-009, TM-CTRL-001, TM-CTRL-002).
   - An independent reviewer (not the author) is recorded, dated before approval.
   - The approver is the role the organisation names, usually the Test Lead, and isn't the author.
   - The approved version and date are recorded.
   - Approval is renewed when an update changes the risks addressed, the criteria or the tailoring.

**Output.**

1. The checklist table: row, check, result, supporting text.
2. The tailoring list.
3. The placeholder findings.
4. A summary of required rows not met.
5. The items a person must decide: every partly met or not met row, and row 3, which is a judgement.

**Stop and ask** when:

- the document may not be a product test strategy;
- three or more of the nine required rows are not met, which suggests the wrong document or checklist;
- a tailoring reason exists but its approver is unclear.

## Organisation test strategy

The organisation test strategy sets the approach that every product follows, with the test policy as its principles. To draft or check its sections, use [references/organisation-test-strategy.md](references/organisation-test-strategy.md) (TM-TMPL-006). Each product test strategy then records only what differs from it.
