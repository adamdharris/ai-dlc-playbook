# High-signal prose reference

Use this file only for **Edit** work or prose-focused findings in **Detect**.

## Core principles

- **Preserve the author's real voice**: Notice the draft's vocabulary, cadence,
  bluntness, uncertainty, and level of polish. Leave strong human sentences
  alone.
- **The portability test**: If a sentence could move unchanged to another
  company, project, or product, it is filler. Cut it or replace it with
  concrete facts.
- **Make the minimum effective edit**: Fix slop patterns, delete filler, and
  untangle convoluted sentences. Do not flatten an engineer's blunt warning into
  corporate neutrality.
- **Show, do not tell**: Let facts, metrics, and code carry the emphasis.
- **Lead with the point**: Cut generic throat-clearing and front-load the
  conclusion when that improves clarity.

## Banned words

Delete on sight unless explicitly quoted as an example:

- *Buzzwords & jargon*: delve, foster, leverage, utilize, facilitate, empower,
  streamline, robust, cutting-edge, paradigm shift, game changer,
  revolutionary, transformative, elevate, embark, supercharge, harness,
  ever-evolving
- *Metaphorical inflation*: tapestry, realm, beacon, multifaceted, meticulous,
  intricate, paramount
- *Puffery markers*: "this changes everything", "marks a pivotal moment",
  "stands as a testament to"

## Fluff adverbs and empty connectors

Cut when they add zero technical meaning:

- *Filler adverbs*: fundamentally, crucially, inherently, actually, truly,
  honestly, simply, literally
- *Throat-clearing phrases*: "it's worth noting that", "it is important to
  remember", "at the end of the day", "when it comes to", "at its core",
  "in today's world", "the reality is"

## Structural slop patterns to eliminate

| Pattern | Bad | Good |
|---|---|---|
| Binary contrasts | "It's not about the model. It's about the evaluation." | "Evaluation quality determines model success." |
| Throat-clearing openers | "Here's the thing: caching saves money." | "Caching cut monthly Snowflake compute by 40%." |
| Faux-insight setups | "What nobody tells you about dbt models is..." | "Large dbt models create hidden table locking." |
| Colon reveals | "The best part: it runs offline." | "It runs offline without network access." |
| Dramatic fragments | "Zero friction. Instant deploys. That's the promise." | "Deploys complete in two minutes via GitHub Actions." |
| Superficial analysis | "...added caching, underscoring our focus on performance." | "...added caching, reducing p95 latency from 800ms to 90ms." |
| Weasel attribution | "Experts agree that microservices add complexity." | "Distributed traces show cross-service latency accounts for 60% of total delay." |
| Interpretive metadiscourse | "This distinction matters more than you think." | Delete it and let the facts carry the weight. |
| Synonym cycling | "The bot parses the code. The assistant checks tests. The agent reports bugs." | "The agent parses code, runs tests, and reports bugs." |
| Fake-profound kickers | "The future isn't coming. It's already here." | "Run `npm test` to verify the build." |
| Formatting slop | Emoji headings; random bolding mid-sentence. | Clean GitHub-Flavored Markdown per the [Markdown Style Guide](../../markdown-style-guide.md). |
| Em dash crutches | Multiple em dashes across consecutive sentences. | Prefer commas, full stops, or parentheses. |
