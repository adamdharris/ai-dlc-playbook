# High-Signal Writing Self-Evaluation

Execute this checklist immediately after completing an edit, structuring, or audit pass. Answer each check with Pass or Fail. If any check fails, fix the text before presenting the final result.

---

## 1. High-Signal Prose and Voice Preservation

- [ ] **Point intact**: Does the edit preserve the author's technical point without introducing unverified claims, metrics, or invented details?
- [ ] **Voice preserved**: Does the writing retain the author's characteristic cadence, vocabulary, bluntness, and level of polish?
- [ ] **Proportional editing**: Is the level of cutting proportional to the actual slop, avoiding aggressive compression that strips out necessary context or technical flavor?
- [ ] **No corporate sanitization**: Have honest assessments, blunt critiques, or engineering warnings been preserved rather than softened?
- [ ] **Portability passed**: Does every retained assertion pass the portability test (specific to this system, code, or context, rather than generic filler)?

## 2. Banned Vocabulary and Fluff Removal

- [ ] **No banned buzzwords**: Are terms like *delve, foster, leverage, utilize, streamline, robust, cutting-edge, transformative, paradigm shift, tapestry, realm, beacon* completely absent?
- [ ] **No filler adverbs**: Are empty adverbs (*fundamentally, crucially, inherently, literally, actually*) removed where they add no distinction?
- [ ] **No throat-clearing**: Are phrases like *"it's worth noting", "at the end of the day", "the reality is"* deleted?

## 3. Structural Slop Elimination

- [ ] **No binary contrasts**: Are all *"It's not X, it's Y"* or *"The question isn't X, but Y"* patterns converted into direct affirmative claims?
- [ ] **No colon reveals**: Are dramatic reveals (*"The best part: ..."*, *"The problem: ..."*) rewritten as natural, plain sentences?
- [ ] **No superficial analysis**: Are trailing participial clauses (*"highlighting...", "underscoring..."*) replaced with concrete cause-and-effect?
- [ ] **No puffery or weasel words**: Are claims backed by named sources/data, or stripped of vague attributions (*"experts agree", "widely considered"*)?
- [ ] **No fake-profound kickers**: Does the piece end on a concrete next step or technical takeaway rather than a poetic aphorism or mic-drop line?
- [ ] **No summary recaps**: Are redundant *"In conclusion"* or *"To summarize"* paragraphs removed?

## 4. Agentic Structure (For Agent-Facing Docs, Skills, & Steering)

- [ ] **Hierarchy enforced**: Are core execution steps in-file, with deep reference or conditional branches pushed behind context pointers (progressive disclosure)?
- [ ] **Checkable completion criteria**: Does every operational step terminate on an observable, checkable condition (preventing premature completion)?
- [ ] **Positive steering**: Are instructions framed around what the agent *should do* rather than purely negative prohibitions?
- [ ] **Leading words leveraged**: Are established, high-leverage terms (*tight loop, tracer bullet, idempotency*) used to recruit pretrained priors cleanly?
- [ ] **No environment caching**: Does the document avoid redundantly copying what the runtime or CLI already provides (`package.json`, `--help`, directory listings)?

## 5. Formatting and Mechanics

- [ ] **Clean markdown**: Are emoji headings and arbitrary bolding removed per the repository's [Markdown Style Guide](../../markdown-style-guide.md)?
- [ ] **Em dash restraint**: Are em dashes (`—`) used sparingly (0 in short copy, $\le 2$ in long copy), with none clustered consecutively?
- [ ] **Sentence rhythm**: Does the text avoid robotic, repetitive sentence lengths and staccato bullet points where running prose is better?

## 6. Detect Mode Quality Gates (If Detect was requested)

- [ ] **Exact quotation**: Does the report quote the exact offending line for each finding?
- [ ] **Rule citation**: Does it name the specific pattern violated?
- [ ] **Actionable fix**: Does it provide a 1-line plain-English fix?
- [ ] **No AI guessing**: Did it refrain from guessing AI percentages or assigning arbitrary probability scores?
