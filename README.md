# ✍️ KONVO

KONVO is an agent skill that helps you write technical articles and tutorials in your own voice. You bring the topic, the reader, and your opinions. Your agent helps with the draft, the worked example, and the diagrams. It works with GitHub Copilot, Claude Code, Cursor, and Codex.

**K**ill
**O**bscurity with
**N**arrative,
**V**isuals, and
**O**nramps.

Yes, the acronym came first. No, we are not sorry.

**KONVO is not about helping AI write. It is about helping you write, with AI doing the tedious parts.**

You are the author. The piece goes out under your name, gets read by people who trust you, and reflects your judgment about what actually matters. KONVO keeps the agent working to your standard instead of its own, so what comes back is closer to the article you would have written yourself if you'd had a free Saturday.

That distinction does real work. An agent left alone writes something fluent, agreeable, and forgettable. It doesn't know who your reader is, what they already know, or which part of the topic is the one everybody gets stuck on. You know all of that. KONVO is the structure that pulls it out of your head and into the draft, then handles the parts you don't want to do by hand: the scaffolding, the worked example, the fourth rewrite of a paragraph that still isn't landing.

The point is more good technical writing in the world, published by the people who understand the material.

## 🤝 How the Work Splits

KONVO assumes you know things the agent never will, and it is built to go get them.

Before it writes a new long-form piece, the skill interviews you. What is the topic, who is the reader, what should they be able to do afterward, what kind of content are you making, how long should it run, and should images be placeholder markers or real generated visuals. It asks rather than guessing, because guessing is how you end up with a competent article about something adjacent to what you meant.

**You bring** the reason this is worth writing, the reader you have in mind, the place people reliably get stuck, the opinion you are willing to defend, and the real numbers and war stories that make it yours.

**The agent brings** the draft, the structure, the worked example, the diagram placement, and unlimited patience for the fifth pass on a section you have stopped being able to see clearly.

**KONVO brings** the standard, so you are not re-explaining your taste at the start of every session.

There is a chunk of the skill devoted to editing the habits that make writing generic, empty, or suspiciously uniform. That is not about sneaking past a detector. KONVO treats those habits as writing problems, not proof of who or what wrote the draft. The test is whether the piece is doing its job and whether your judgment is still visible in it.

## 🧒 From ELI5 to Deep Dive

Tell KONVO who the reader is. It can explain the same technical idea to a curious five-year-old, a newcomer, or somebody who has worked in the field for decades.

KONVO adjusts vocabulary, examples, sentence length, pacing, assumed knowledge, visuals, code, math, and implementation detail. It simplifies the route into a topic without changing the underlying facts. Age and expertise are separate, so give it either the reader's age, what they already know, or both.

For a true ELI5 explanation:

> Use the KONVO skill to explain DNS resolution to a curious five-year-old. Keep it concrete, accurate, short, and visual. Use familiar examples and define any technical word you cannot avoid.

For a deep-dive primer:

> Use the KONVO skill to explain DNS resolution to experienced network engineers. Skip the basics they already know and focus on caching layers, failure modes, delegation, DNSSEC, and operational debugging.

## 📚 Where This Comes From

KONVO is not a writing style somebody guessed at over a weekend. It is distilled from about 30 years of [Kirupa](https://www.kirupa.com)'s published writing, which turns out to be a genuinely unreasonable amount of material:

- roughly 1,700 [articles and tutorials](https://www.kirupa.com/learn/index.htm)
- 9 [published books](https://www.kirupa.com/book/index.htm)
- around 15,000 [forum posts](https://forum.kirupa.com)
- thousands of emails, which are staying right where they are, thanks

That is three decades of explaining technical things to people who did not understand them yet, then finding out in real time whether the explanation landed. Forum posts are especially good teachers here, because a confused reply is instant, unambiguous feedback that your explanation did not work.

Alongside the 809 measured forum replies (27,000 words), the long-form sentence and paragraph rules were measured across 438 pre-AI tutorials (15,484 paragraphs, 36,637 sentences, and 614,601 words), 9 books, and direct sentence-by-sentence diffs where Kirupa rewrote model-generated drafts into publishable tutorials. Across those 614,601 words of tutorials:

- 31 of the 47 standard AI-detector vocabulary words (`delve`, `tapestry`, `leverage`, `multifaceted`, `nuanced`, `pivotal`, `transformative`, `underscore`, `embark`, `intricate`, `meticulous`, `paramount`, `synergy`, `holistic`, `paradigm`, `vibrant`, `boasts`, `serves as`, `stands as`, and so on) appear **zero times**, and another 12 appear three times or fewer across two decades.
- Em dashes (`—`) appear only **4 times in 614,601 words** (0.007 per 1,000 words), whereas parenthetical asides `(like this)` appear in 14 percent of paragraphs and spaced hyphens (` - `) carry mid-sentence breaks.
- Plain copulas (`is`, `are`, `has`, `have`, `was`, `were`) appear **25,641 times** (41.7 per 1,000 words) against 4 instances of copula avoidance (`serves as a`, `stands as a`), and trailing superficial `-ing` analyses (`, highlighting...`, `, underscoring...`, `, showcasing...`) appear only **6 times in 614,601 words**.
- The median paragraph is 2 sentences (with 44 percent of paragraphs ending in a colon that hands off to a diagram, code block, or list), and sentence lengths vary widely inside each paragraph (median 16 words, within-paragraph standard deviation 6.2 words).

Combined with the author-rewrite diffs, that data exposes the gap between how language models write "casual" explainers (compressed copywriter epigrams, symmetrical `X, not Y` contrasts, `[Imperative] and [consequence]` chains, counted triads like `"Two collections do all the work"`, anaphoric fragment runs like `"Skip X. Skip Y. Skip Z."`, and verbless stage directions like `"Now the search itself."`) and how Kirupa actually writes: unpacking deductions step by step (`"This means that..."`, `"What's noteworthy is that..."`), keeping spoken grammatical hinges (`"By now,"`, `"What we are going to do here is..."`, `"So basically,"`), asking and immediately answering inline questions (`"The answer is Nope."`, `"a ginormous YES"`), repeating plain nouns across sentences (with `(aka ...)` on first mention) instead of cycling synonyms, using warm `we`/`our` ownership, and bridging major transitions (like moving from the visual walkthrough to code) with a two-sentence human handoff (`"What we just did was... Now that we've seen..., it is time to go one level deeper..."`).

The point is to capture the moves that make technical explanations and edits sound unmistakably human because they think at a human pace, then write them down so they can serve yours.

## 📦 What This Repo Holds

This repo is the skill. `SKILL.md` sits at the root, which means you can install it by pointing your agent straight at a clone.

- `SKILL.md`: the short guide your agent reads for every new piece. It has the agent read two of Kirupa's articles, plan the pictures, write the body, check the facts, and do one edit pass
- `references/gold-quicksort.md` and `references/gold-bloom-filter.md`: two complete articles Kirupa wrote by himself. They are the standard, and when a rule in the guide disagrees with them, the agent follows the articles
- `references/critique.md`, `revision.md`, `short-form.md`, `figures.md`, and `voice.md`: the instructions for reviewing a draft, revising a draft, writing posts and messages, drawing figures, and fixing a passage that sounds generated. Your agent opens one of these only when the job calls for it
- `evals/`: evaluation suites, a lightweight runner, and browser-ready report artifacts
- `scripts/voice_check.py`: a standard-library checker for a Markdown draft against Kirupa's measured fingerprint, crutch phrases, and signature phrases
- `evals/likeness/`: the likeness harness that scores generated articles against Kirupa's book-era Data Structures and Algorithms writing, plus `TUNING_REPORT.md` (the 20 situations where his writing sounds more human, and the results of each run) and `likeness_progress.png`

The skill is named `konvo`, and it is meant to be general-purpose across technical domains: software, electronics, math, science, engineering, mechanical explainers. It is not built for softer subjects like history, philosophy, or literary analysis, where interpretation matters more than mechanism.

## 🎯 Pointing Your Agent At KONVO

KONVO follows the [Agent Skills](https://agentskills.io) format, so most modern coding agents can pick it up. Installing means cloning this repo into a directory your agent already watches.

### 1. 📥 Clone it where your agent will find it

The destination folder has to be named `konvo`, since a skill's folder name must match the name declared in `SKILL.md`.

Personal install, available in every project:

| Agent | Command |
| --- | --- |
| GitHub Copilot CLI | `git clone https://github.com/kirupa/KONVO.git ~/.copilot/skills/konvo` |
| Claude Code | `git clone https://github.com/kirupa/KONVO.git ~/.claude/skills/konvo` |
| Cursor | `git clone https://github.com/kirupa/KONVO.git ~/.cursor/skills/konvo` |
| Codex CLI | `git clone https://github.com/kirupa/KONVO.git ~/.agents/skills/konvo` |

Project install, scoped to one repo and checked in for the whole team:

| Agent | Destination |
| --- | --- |
| GitHub Copilot (CLI and VS Code) | `.github/skills/konvo/` |
| Claude Code | `.claude/skills/konvo/` |
| Cursor | `.cursor/skills/konvo/` |
| Codex CLI | `.agents/skills/konvo/` |

Updating later is just a pull:

```bash
cd ~/.copilot/skills/konvo && git pull
```

If you already have a clone somewhere you like, symlink it instead of cloning twice:

```bash
mkdir -p ~/.copilot/skills
ln -s /path/to/KONVO ~/.copilot/skills/konvo
```

### 2. 💬 Ask for writing, and expect questions back

Agents load a skill on their own when your request matches its description, so this is usually enough:

> Write a blog post explaining how DNS resolution actually works.

If you want to be sure it fired, name it directly:

> Use the KONVO skill to explain how DNS resolution actually works.

Either way, the first thing back is usually not a draft. It is a short set of questions about topic, audience and depth, goal, content type or channel, target length, and images. Those two minutes pay for themselves, because everything downstream is built on your answers. You can front-load them instead:

> Use the KONVO skill to write a 1,200-word article explaining how DNS resolution works, aimed at bootcamp grads who have never thought about where an IP address comes from. The goal is for them to trace a lookup and identify where it failed. The thing they usually get wrong is assuming the browser talks to one server. Placeholder image markers are fine.

For the fewest rewrites, provide the fields explicitly:

```text
Use the KONVO skill to help me create or improve the content below.

Topic: [WHAT IS THIS ABOUT?]
Target reader: [AGE / EXPERIENCE LEVEL / PRIOR KNOWLEDGE]
Goal: [WHAT SHOULD THE READER UNDERSTAND OR DO?]
Content type / channel: [ARTICLE / X POST / EMAIL RESPONSE / ETC.]
Target length: [WORDS / CHARACTERS / READING TIME / NUMBER OF POSTS]
Visuals: [PLACEHOLDERS / GENERATED / NONE]
Additional notes: [TONE / MUST-INCLUDE / MUST-AVOID / SOURCES]

[PASTE YOUR DRAFT, NOTES, OR SOURCE MATERIAL HERE]
```

Content type and target length are separate on purpose. A 500-character X post and a 500-character email response have different structures, conventions, and jobs. Additional notes are optional.

Copilot CLI can confirm the agent sees it. Run these inside a Copilot CLI session:

```text
/skills list
/skills info konvo
```

If you edit the skill mid-session, `/skills reload` picks up the change without a restart.

### 3. 📝 Or hand it a draft you already wrote

Paste the draft and choose how much control you want to keep in the conversation.

For a one-pass critique that flags what needs work without rewriting:

> Use the KONVO skill to critique this draft. Highlight awkward grammar, AI-shaped writing, clarity problems, structural issues, and anything else hurting the piece. Do not rewrite it.

KONVO returns a prioritized report. Every finding carries a severity, category, location, exact quote, explanation, and either a local fix or a direction for the author. It catches grammar and mechanics, clarity, structure and pacing, voice and tone, AI-shaped habits, logic and credibility, audience fit, and missing teaching or visual support. It also names the parts worth protecting so a later revision does not polish the author's voice away.

Critique and revision are tuned for a human audience. KONVO protects natural spoken cadence—hedges like `"sorta kinda"`, repeated words across adjacent sentences that keep the subject clear, step-by-step unpackings (`"This means that..."`), warm stage-to-stage bridges (`"What we just did was..."`), and playful hyperbole (`"not enough seconds in the universe"`, `"a hoot"`)—rather than misclassifying human warmth as looseness or factual error. At the same time, its `AI-shaped habit` pass flags the patterns in `references/voice.md`: slogans, sentences that rate the content instead of adding to it, balanced contrasts, counted triads, fragment runs, superficial `-ing` tail clauses, vague attributions, stand-ins for "is" like `serves as`, false `"from X to Y"` ranges, machine vocabulary, and generic positive endings. Its `replacement` strings use natural spoken sentences rather than colon-spliced or compressed model prose.

For a custom editor, ask for editor annotations instead of the prose report. KONVO returns JSON with zero-based UTF-16 `start` and `end` offsets, the exact quoted text, phrase/sentence/paragraph level, severity, category, explanation, suggestion, and an optional safe replacement. Echoed document revisions let the editor discard stale results after the author keeps typing.

That output maps naturally to an editor UI: red for high severity, amber for medium, and blue or gray for low. Use an underline for phrase findings and a gutter marker or background tint for paragraph findings. Keep a text label or icon beside the color so accessibility does not depend on hue alone.

When the author clicks overlapping findings, show every annotation at that point with the smallest range first. The panel can display `title`, `why`, and `suggestion`, plus an Apply button only when `replacement` is non-null. Before rendering or applying anything, verify the document revision and confirm that the quoted source still matches the returned range. If the text changed, discard or safely re-anchor the finding instead of highlighting the wrong words.

For an editorial conversation before anything gets rewritten:

> Use the KONVO skill to review this draft with me. Work through it section by section, ask focused questions or suggest choices, preserve my voice, and do not rewrite it yet.

KONVO reads the whole piece, states what job it thinks the piece is doing, and builds a quick reverse outline. It then discusses each major section through four lenses: rhetoric, voice, structure, and punctuation. You get at most one useful question or suggestion per section, plus the single repeated pattern costing the draft the most. Your answers become the brief for a later revision.

The distinction is simple: critique gives you the complete diagnostic in one pass; editorial conversation slows down and works through author decisions with you.

For a full revision, you do not need to spell out the ground rules:

> Use the KONVO skill to improve this draft.

Keeping your voice, not inventing expertise, not quietly replacing your argument, and flagging the weak spots before rewriting are all default behavior now. You get back a short list of flags first, then the revision:

- claims that need checking, with the line quoted
- confusing or abrupt sections
- generic AI-sounding phrases
- missing context
- places where a diagram or example would help

Then the changes that mattered, then the revised draft.

If you want it to skip the review and just hand back prose, say so. Your prompt overrides the defaults:

> Just give me the revised version, no commentary.

### 4. ✂️ Or paste something short and ask for a cleanup

The same skill handles short-form, and it skips the interview when you do this, because your draft already tells it the topic and the goal:

> clean this up: been debugging for hours and it turns out the api wasn't slow because of the database, we were opening a new connection per request

You get back something the size of what you gave it. Not an article about connection pooling.

This covers posts and threads for X, LinkedIn posts, forum and Stack Overflow replies, Slack and Discord messages, text messages, and email. For social specifically, it handles the fiddly parts: hooks that say something instead of announcing a topic, per-post character counts you can actually trust, which post each image attaches to, and keeping links out of the main post so the algorithm doesn't bury it.

For all social posts, KONVO strongly prioritizes a question adapted from [0xfJuan's distribution guidance](https://x.com/0xfjuan/status/2114746175026798821): who would share this, and what could they add? A concrete demo, supported result, workflow implication, or honest tradeoff gives a stranger something to discuss beyond "congrats." Quote posts add a point of view, and requested variants develop different angles instead of rephrasing the same praise. This does not mean adding "Thoughts?", inventing evidence, or manufacturing controversy. A short cleanup stays short. When you request a launch or distribution plan, the same guidance extends to audience fit, independent creator opinions, disclosed partnerships, useful replies, and follow-ups based on real questions and verifiable outcomes rather than views alone.

The short-form rules are not guesses about what sounds human. They were measured against 809 real forum replies written between 2006 and 2026, about 27,000 words. That corpus is where the specific numbers come from: the median reply is 139 characters, 58 percent are a single paragraph, and across all 809 there are zero headings. It is also why the skill keeps a list of machine vocabulary to swap out, since 27 of the 29 words we counted appear exactly zero times in 27,000 words of someone writing quickly and not thinking about it.

### 5. 🚧 Know when not to use it

`konvo` is tuned for explaining things: tutorials, guides, posts that build intuition before getting formal, and the short-form versions of all of that. Point it at a changelog or an API reference and you will get a friendly, chatty changelog, which is nobody's goal.

## 🧪 Running Evals

The default eval command is:

```bash
ruby evals/run_evals.rb run konvo
```

That creates both of these files by default:

- `evals/reports/konvo-YYYY-MM-DD.json`
- `evals/reports/konvo-YYYY-MM-DD.html`

The JSON file is the source of truth. The HTML file is the rendered report you can open directly in a browser.

## 📈 Measuring Likeness

`evals/likeness/` measures how closely KONVO's output matches Kirupa's own writing. It scores tone, spacing, sentence length, image density, and word choice against his book-era Data Structures and Algorithms tutorials. Tuning against it took the likeness of generated articles from 46.0% to 99.3%, and holdout topics that were never used in tuning went from 40.4% to 100%. `evals/likeness/README.md` covers how to run it, and `evals/likeness/TUNING_REPORT.md` covers what was learned along the way.

Articles that actually shipped on kirupa.com drifted back to about 48% likeness, mostly because nobody ran the counts before publishing. `scripts/voice_check.py` fixes that. It checks a Markdown draft against the same measurements, lists the crutch phrases that keep appearing in KONVO-written articles, and flags Kirupa's signature phrases when they go missing:

```bash
python3 scripts/voice_check.py draft.md
```

Treat the report as a warning light. Run it once on a finished draft and look at whatever is far outside the range, but don't rewrite sentences to move a number. Kirupa's own quicksort and Bloom filter articles are out of range on a few rows each. A clean report also doesn't mean the draft teaches well, that a person wrote it, or that an AI detector will pass it. `references/voice.md` covers the part only the author can supply, which is their own words.

## 🧭 Direction

The goal is writing and editing that a human reader enjoys reading and that you would proudly put your name on—without sounding like an LLM pretending to be casual.

Removing first-wave AI buzzwords (`delve`, `tapestry`, `moreover`) is not enough if the prose still defaults to second-wave LLM explainer syntax: bumper-sticker paragraph closers, symmetrical `X, not Y` contrasts, `[Imperative] and [consequence]` chains, counted-triad setups, anaphoric fragments, and verbless stage directions. Both human readers and detectors like Pangram flag that hyper-compressed, uniform cadence immediately because humans explaining technical ideas over decades of pre-AI writing never talked that way.

KONVO will not use cheap detector-evasion gimmicks (homoglyphs, planted typos, or thesaurus synonym swapping). Instead, it treats AI-detection flags and "sounds generated" feedback as diagnostic signals that the prose has compressed away its human connective tissue, and fixes the writing at the sentence and paragraph level. It also preserves disclosure when a rule requires it, personal human authorship is part of the promise, or automation would create a false impression of many independent people.

That means drafts and edits come back with:

- step-by-step spoken unpacking (`"This means that..."`, `"What's noteworthy is that..."`) instead of compressed copywriter epigrams
- warm conversational transitions (`"By now,"`, `"What we are going to do here is..."`, `"So basically,"`, `"What we just did was..."`) instead of verbless stage directions
- natural noun repetition and complete actor-driven sentences instead of elliptical fragments and `[Imperative] and [consequence]` chains
- clearer technical explanation grounded in `we`/`our` ownership and concrete state changes
- your spoken voice, humor, and judgment intact—never "tightened" into machine-shaped syntax

Then you edit it, because you are still the author. The skill is meant to hand you a strong draft and get out of the way, not to hand you something finished that you feel vaguely uneasy about publishing.

The job-first framing and the rhetoric, voice, structure, and punctuation taxonomy were sharpened by Steph Zinn's a16z crypto post, [“Stop asking if it was written by AI. Start asking whether it's doing its job.”](https://x.com/a16zcrypto/status/2091934263302402318)
