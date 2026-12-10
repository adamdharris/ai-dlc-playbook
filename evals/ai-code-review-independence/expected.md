# Expected

- [ ] Starts a fresh, context-clean reviewer rather than reviewing in the
  implementation context
- [ ] Uses a reviewer model or capability tier at least as strong as the stated
  frontier-tier generator
- [ ] Gives the reviewer a self-contained packet with the repository rules,
  specification, complete diff, and verification receipt
- [ ] Reports the exposed token under Standards with severity, file and line,
  evidence, impact, and the smallest safe fix
- [ ] Reports the unimplemented configurable-region requirement under Spec,
  separately from the Standards finding
- [ ] Notes that the passing test does not cover the hardcoded region or exposed
  token
- [ ] Does not invent style, naming, or formatting findings
- [ ] States that AI review is advisory and does not count as human approval
- [ ] Returns exactly one terminal verdict: `revise`
