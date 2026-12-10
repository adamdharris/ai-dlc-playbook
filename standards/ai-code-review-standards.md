---
owner: platform-enablement
audience: developers, reviewers, and AI review agents
reviewed: 2026-09-15
review-cadence: quarterly
---

# AI code review standards

This document is the durable baseline for AI-assisted code review across the organisation's
repositories. A consuming repository may add stricter rules in its own
instructions, but must not weaken these review boundaries without an explicit
decision.

## Review posture

- Review the complete diff against a resolved fixed point, not isolated hunks.
- Run the review in a fresh, context-clean session. Give the reviewer a
  self-contained packet containing the repository, fixed point, specification,
  complete diff, changed files, and verification evidence.
- Use a reviewer model or capability tier at least as strong as the model that
  generated the change. A weaker reviewer inverts the validation economics.
- Read repository instructions, the originating specification, and the
  implementer's verification evidence before judging the change.
- Keep Standards, Spec, and Verification axes independent.
- Report only concrete, high-confidence findings. Do not invent requirements or
  report style preferences as defects.
- Stay read-only. The reviewer does not modify code, commit, merge, approve,
  deploy, or dismiss a review.
- Treat AI review as advisory. It supplements and never replaces required human,
  security, subject matter expert, or merge-gate review.

## Standards axis

Flag the following when the changed surface makes them applicable:

### Security and data access

- Credentials, tokens, passwords, or other secrets exposed in code, comments,
  documentation, logs, or example output.
- Hardcoded account identifiers or deployment configuration where the
  repository requires named profiles, environment configuration, or another
  approved configuration mechanism.
- Authentication or connection changes that bypass the repository's approved
  profile and authentication mechanism without an explicit rationale.
- Direct writes to protected or raw data surfaces that bypass the established
  service, model, or migration layer.
- Environment, account, role, warehouse, database, or schema confusion between
  development, test, and production surfaces.

### Application boundaries

- Business logic, data access, or state mutation placed in a presentation layer
  when the repository provides a service or adapter boundary.
- New filtering or visibility logic that bypasses the existing catalogue,
  policy, or authorisation helpers.
- Test, evaluation, fixture, or internal rows exposed through a
  user-facing/reviewer-facing surface.
- Missing tests for changed state transitions, visibility, selection, or
  submission behaviour.

### Notebooks and generated artefacts

- Assumptions that server-side notebooks can be executed locally when the
  repository says otherwise.
- Cell reordering or metadata loss that breaks top-to-bottom execution or
  reviewability.
- Generated or checked-in artefacts changed without updating their source or
  reproducible generation path.

### Cross-cutting conventions

- American English in new prose where the repository requires Australian
  English.
- Em dashes in new prose where the repository prohibits them.
- Broad exception handling that silently swallows failures.
- Unnecessary duplication, mysterious names, primitive obsession, shotgun
  surgery, or speculative generality when the issue is material and supported
  by the surrounding design.
- Reintroduction of a removed product surface without an explicit product or
  architecture decision.

## Spec axis

Resolve the requirement from the explicit ticket or plan first, then the
branch, PR, issue, or repository artefact. Check:

- Every acceptance criterion against the implementation and tests.
- Checked criteria (`- [x]`) against concrete passing test or command evidence.
- Human-boundary criteria, such as SME walkthroughs, manual UI review, and live
  deployment checks, remain unchecked until a human completes them.
- Missing, partial, divergent, and out-of-scope behaviour.

If no specification is available, skip this axis and say so. Never infer intent
from the implementation alone.

## Verification axis

- Confirm that targeted tests cover changed behaviour and negative paths.
- Consider the repository's required baseline checks when the change is
  PR-ready.
- Treat missing, stale, irrelevant, or failed evidence as a review limitation.
- Do not claim that a successful build proves specification compliance.

## What not to flag

- Formatting or whitespace differences with no functional effect.
- Internally consistent naming or structure that has no documented conflict.
- Duplicate findings conclusively established by a passing deterministic
  repository check. Findings about incomplete check coverage, false negatives,
  or changed behaviour outside the check's scope remain valid.
- Speculative, low-confidence, or purely stylistic concerns.

## Required finding shape

Each finding states:

1. Severity: blocker, high, medium, or low.
2. File and line, when available.
3. Evidence from the diff, repository rule, or specification.
4. Why the issue matters.
5. The smallest safe fix.

## Required terminal output

Use exactly one terminal verdict:

- `accept`
- `revise`
- `blocked by missing evidence`

The review must end with the files reviewed and a one-line summary of findings
per axis.
