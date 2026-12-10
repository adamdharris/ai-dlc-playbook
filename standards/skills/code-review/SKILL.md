---
name: code-review
description: Independent, read-only review of a pull request, branch, or working-tree diff against repository standards, the originating specification, and verification evidence. Use before accepting or merging any change, especially AI-generated or AI-assisted changes.
---

# Code review

Review a change independently and report only concrete, high-confidence
findings. This skill is report-only: do not edit files, commit, push, merge,
approve, deploy, or dismiss a review.

AI review is advisory. It supplements and never replaces required human,
security, subject matter expert, or merge-gate review.

## Inputs

- The repository path and branch or pull request.
- A fixed point for the diff, or the repository's default integration branch.
- The ticket, plan, issue, or acceptance criteria when available.
- The implementer's verification receipt, if one exists.
- The model or capability tier that generated the change, when AI contributed.

Read the repository's instructions first, then consult
[AI code review standards](../../ai-code-review-standards.md) and any
path-specific standards before judging the change.

## Steps

1. Start a fresh, context-clean reviewer session. Give it only a self-contained
   review packet containing the repository, fixed point, specification,
   complete diff, changed files, verification evidence, and generator model or
   capability tier. The reviewer must be at least as capable as the generator.
2. Resolve the fixed point and inspect the complete diff, changed files, and
   commit list. Confirm that the diff is non-empty.
3. Locate the originating requirement in the order supplied by the repository:
   explicit ticket or plan, branch or commit reference, issue, then acceptance
   criteria. If no specification exists, state that the Spec axis is skipped.
4. Review the Standards axis against repository instructions, relevant
   standards, tooling configuration, and the AI review standards document.
5. Review the Spec axis independently. Check every acceptance criterion against
   the diff and evidence; flag missing, partial, divergent, or out-of-scope
   behaviour.
6. Review verification evidence. Confirm that tests or other checks cover the
   changed behaviour, including negative paths and boundary conditions.
7. Return one terminal verdict: `accept`, `revise`, or `blocked by missing
   evidence`. Every finding includes severity, file and line where available,
   evidence, impact, and the smallest safe fix.

## Rules

- Keep Standards and Spec findings separate. Do not hide a failed axis behind a
  passing one.
- Report only issues that are actionable and supported by repository rules,
  requirements, or observable behaviour.
- Treat checked acceptance criteria as claims requiring concrete passing
  evidence. Keep human-boundary criteria unchecked until a human performs the
  required review.
- Skip formatting-only differences and duplicate findings conclusively
  established by a passing deterministic check. Report incomplete check
  coverage, false negatives, and changed behaviour outside the check's scope.
- Record AI review as advisory evidence, never as human approval.
- Use Australian English and no em dashes in review output.

## Output

```text
## Verdict
<accept | revise | blocked by missing evidence> - <one-sentence rationale>

## Standards
<severity; file:line; evidence; impact; smallest safe fix,
or "No high-confidence findings.">

## Spec
<severity; requirement; evidence; impact; smallest safe fix,
"Skipped because no spec was supplied.", or "No high-confidence findings.">

## Verification
<coverage assessment and missing evidence>

## Files reviewed
<concise list>

## Summary
<one-line count of findings per axis and the worst issue within each axis>
```

## Verification

- The fixed point resolves and the diff reviewed is non-empty.
- The review ran in a fresh context with a self-contained packet, using a
  reviewer at least as capable as the generator.
- Every applicable axis has an explicit result.
- Every finding is high-confidence and includes severity, file and line where
  possible, evidence, impact, and the smallest safe fix.
- The output does not represent AI review as human approval.
- The final verdict is exactly one of `accept`, `revise`, or `blocked by missing
  evidence`.
