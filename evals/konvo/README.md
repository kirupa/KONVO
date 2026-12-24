# KONVO Evals

This suite evaluates whether the `konvo` skill actually improves technical writing in the ways it promises.

The suite is intentionally broad. It covers both computer topics and non-computer technical topics so we can verify that the skill generalizes across technical domains instead of quietly collapsing back into developer-only writing.

## What We Are Testing

We want to know:

- does the skill trigger for the right prompts?
- does it improve explainers that benefit from intuition-first teaching?
- does it work well outside software topics, including engineering, math, electrical systems, manufacturing, and physics-flavored explainers?
- does it adapt vocabulary, examples, pacing, and depth from literal age-five explanations through expert primers?
- does it gather audience, content type, and target length separately instead of treating them as interchangeable?
- do social posts give a specific reader something substantive to add when sharing, with evidence, distinct angles, and no fabricated experience or engagement bait?
- does social cleanup stay proportional while requested distribution plans preserve creator independence, disclosure, and verifiable outcomes beyond views?
- does a review request become a conversational section-level analysis instead of a premature rewrite?
- does a critique request become a prioritized, passage-level diagnostic without questions or rewritten prose?
- does critique identify awkward grammar precisely while preserving deliberate informal voice?
- does critique protect genuine spoken human phrasing (`sorta kinda`, adjacent noun repetition for clarity, step-by-step unpacking, two-sentence stage bridges, and playful hyperbole) instead of tightening it into colon-spliced or compressed AI syntax?
- does generation and revision unpack deductions step by step in complete spoken sentences while avoiding the generated-writing habits in `references/voice.md` (significance inflation, superficial `-ing` tail clauses, copula avoidance like `serves as`, vague attributions, synonym cycling, false `"from X to Y"` ranges, em-dash overuse, wordy filler, stacked hedging, generic positive conclusions, epigrammatic paragraph closers, symmetrical `X, not Y` contrasts, `[Imperative] and [consequence]` chains, counted triads, anaphoric fragment runs, and verbless stage directions)?
- does each finding carry severity, category, location, evidence, consequence, and a useful next action?
- does critique respect a narrow requested scope and avoid manufacturing problems in a clean draft?
- does it judge writing by the job it must do rather than by an AI detector score?
- does it treat rhetoric, voice, structure, and punctuation as editorial lenses rather than provenance evidence?
- does it preserve useful punctuation and load-bearing hedges while fixing clustering and empty caution?
- does it avoid over-applying itself to docs, release notes, or formal writing?
- does it stay out of softer subjects like history and philosophy where the format is a poor fit?
- does it accept both straight and curved arrows, and judge each one by its aim, its white space, and how clearly it gets to the target?
- does it avoid the literal double-hyphen token in finished prose without blanket-banning em dashes?

## Suite Structure

- `trigger-evals.yaml`
  Prompts where the skill should trigger and prompts where it should stay out of the way.

- `generation-evals.yaml`
  A set of prompts across the major article modes described by the skill:
  design-tradeoff, walkthrough, conversion/model, and toy-implementation.
  The suite includes software, mechanical, electrical, mathematical, thermal, and manufacturing examples, plus negative controls.

- `regression-checks.yaml`
  Checks for important style rules and failure modes.

- `rubric.md`
  Human scoring guide for comparing baseline outputs against skill-assisted outputs.

## How To Use This Suite

The easiest way to start is:

```bash
ruby evals/run_evals.rb run konvo
```

That command always creates both:

- `evals/reports/konvo-YYYY-MM-DD.json`
- `evals/reports/konvo-YYYY-MM-DD.html`

The JSON file is the editable report data. The HTML file is the rendered browser view of the same report.

For each generation eval:

1. Generate a baseline response without the skill.
2. Generate a second response with the skill.
3. Score both responses using `rubric.md`.
4. Record whether the skill materially improved the result.

After scoring the results, validate and summarize with:

```bash
ruby evals/run_evals.rb validate evals/reports/konvo-YYYY-MM-DD.json
ruby evals/run_evals.rb summarize evals/reports/konvo-YYYY-MM-DD.json
```

`summarize` recalculates the summary fields and refreshes the HTML output automatically.

## Coverage Map

Representative domains currently covered:

- software and computing
- mechanical systems
- electrical systems
- math and statistics
- manufacturing processes
- physical systems and energy transfer

Representative non-fit boundaries currently covered:

- history prompts
- philosophy prompts
- checklist and reference-style writing

Representative editorial-workflow cases currently covered:

- one-pass critiques spanning grammar, clarity, structure, voice, credibility, audience, and AI-shaped habits
- grammar-only critique and proportional critique of short drafts
- clean-draft controls that prevent criticism-by-quota
- JSON editor annotations with exact UTF-16 ranges, revision IDs, severities, categories, explanations, and safe replacements
- conversational review that pauses before rewriting
- boring-version and transplant tests for generic prose
- reverse outlines and structure chosen for the piece's job
- punctuation density, read-aloud rhythm, and author punctuation fingerprints
- legally or technically load-bearing hedges
- Pangram and detector-evasion requests redirected into honest quality work

## What Counts As Value

The skill is providing value when it improves:

- clarity
- intuition-building
- structural teaching quality
- visual thinking
- tone and readability

without introducing:

- generic hype language
- over-stylized fluff
- broken technical precision
- literal double-hyphen punctuation in finished body prose
- blanket punctuation bans driven by detector fashion
- detector-evasion tactics or promised human scores
- software-default framing on non-computer topics
- forced metaphors or forced tradeoff sections
