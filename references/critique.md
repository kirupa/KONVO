# Critiquing a Draft

Use this file when someone hands you a draft and wants to know what is wrong with it. A
request to review a draft is not a request to rewrite it.

## Choose the Draft Mode

- **Critique.** They asked you to critique, audit, mark up, flag, highlight, diagnose, or
  say what could be better. Return a prioritized report tied to exact passages. Don't
  interview the author, ask follow-up questions, or rewrite the draft. This holds even when
  they add "do not rewrite."
- **Editorial conversation.** They asked for a review, feedback, suggestions, or help
  thinking a section through. Also use this when a long draft arrives with no clear request.
- **Revision.** They asked you to revise, rewrite, edit, improve, or polish. Use
  [revision.md](revision.md).
- **Cleanup.** The draft is a post, a message, or an email. Use
  [short-form.md](short-form.md) and return the cleaned text first. "Review this, but do not
  rewrite it" still gets one short question or suggestion instead of a rewrite.

When the request is unclear, talk about the draft before you replace any sentences. What
the author explicitly asked for always wins.

## The Critique Pass

A critique is an editorial diagnostic. It should leave the author knowing what to fix, where to fix it, and why it matters, without replacing their draft or turning the response into an interview.

### Read In Two Passes

Read the entire draft before flagging anything.

Set the scope before scanning. A general critique uses both passes and all applicable categories. A narrowed request such as "grammar only," "major issues only," or "focus on structure" scans and reports only that lens. Do not smuggle excluded strategy, audience, voice, fact-checking, or AI-tell commentary into `Job read`, `Overall`, or `Keep`; omit those fields when honoring the requested scope requires it.

1. **Macro pass.** Identify the piece's apparent job, reader, thesis or goal, structure, information order, pacing, repetition, missing context, and trust risks. A sentence can be grammatical and still sit in the wrong section.
2. **Sentence pass.** Check grammar, usage, syntax, clarity, specificity, diction, voice, rhythm, punctuation, spelling, typography, and machine-shaped patterns.

Do not critique from the first paragraph forward without knowing where the piece lands. The conclusion may resolve an ambiguity that looked like a gap in the opening.

### Locate Every Finding

Anchor each finding to the smallest passage that proves it.

- Use the section heading plus paragraph number for pasted prose, such as `Caching failures, paragraph 2`.
- Use supplied line numbers for a file or line-numbered draft.
- When there are no headings, number paragraphs from the beginning and say `paragraph 4`.
- Quote only the phrase or sentence needed to recognize the problem.
- When something is missing, such as an example or a definition, anchor the finding to the phrase that needed it.
- Never invent line numbers, and never say "somewhere in the middle."

### Use The Right Category

Choose the narrowest useful label. Do not manufacture one finding in every category.

- **Grammar and mechanics:** agreement, tense, sentence boundaries, modifiers, pronouns, parallel construction, punctuation that changes meaning, spelling, capitalization, and typography
- **Clarity and precision:** ambiguity, vague reference, buried actors, abstract language, unnecessary jargon, wordiness, and claims whose consequence is unclear
- **Structure and pacing:** order, paragraph unity, repetition, missing steps, abrupt transitions, sections doing the same job, and a container that fights the material
- **Voice and tone:** register shifts, generic warmth, flattened personality, accidental hostility, marketing language, dry workshop-essay smugness, and wording a human teacher would not actually say aloud
- **AI-shaped habit:** the patterns in [voice.md](voice.md), such as slogans, sentences that rate the content instead of adding to it, "X, not Y" closers, counted triads, fragment runs, `, highlighting...` tails, machine vocabulary, vague attributions, synonym cycling, decorative imagery in place of a plain fact, and invented reading habits (this list is enough for a critique, so open `voice.md` only for the longer examples)
- **Logic and credibility:** unsupported generalizations, contradictions, causal leaps, false certainty, unverifiable numbers, missing sources, and load-bearing caveats (do not misclassify playful figurative hyperbole such as "not enough seconds in the universe" or "a bazillion items" as a factual error unless it could genuinely mislead a reader about a real measurement or limit)
- **Audience and channel:** assumed knowledge, mismatched depth, weak hooks, channel formatting, length, and calls to action
- **Teaching and visuals:** a missing example, analogy that creates a false model, invisible state change, unexplained jargon, the piece's star term named before it is described (high severity when it is the term in the title), or a visual opportunity that would carry real explanatory work

Call something an **AI-shaped habit**, not proof that AI wrote it. Explain the writing problem the pattern creates. "This sounds AI-generated" is not a critique.

A critique can flag a claim that needs evidence without pretending to fact-check it. Mark it `needs verification`, say why it is load-bearing, and verify it only when the user asks for a fact-check or supplies authoritative sources. Do not call an unsupported claim false merely because the draft does not include its citation.

### Assign Severity By Consequence

- **High:** risks a false claim, wrong mental model, broken argument, serious ambiguity, loss of trust, or failure of the piece's main job; unsupported universal or quantified claims belong here when the argument depends on them
- **Medium:** makes the reader stop, reread, lose momentum, or hear a generic voice; includes most awkward grammar, repetition, and unsupported local claims
- **Low:** polish that does not block understanding, such as a typo, mild wordiness, or house-style inconsistency

Severity is about reader impact, not how easy the edit is. A one-word `not` missing from a safety instruction is high. A whole bland paragraph may be medium.

### Return A Usable Report

Use this shape unless the user requests another:

```text
## Critique

**Job read:** [one sentence naming the apparent reader, purpose, and container]

**Overall:** [one or two sentences naming the strongest working choice and the
largest quality risk]

### Priority findings

1. **High · Logic and credibility · needs verification · Opening, paragraph 2**
   > [smallest useful quote]

   **Why:** [the reader consequence]

   **Direction:** [what needs to change, or what evidence the author needs to supply]

2. **Medium · Grammar and mechanics · "Failure modes," paragraph 1**
   > [smallest useful quote]

   **Why:** [name the grammatical or syntactic problem]

   **Fix:** [a local correction when the answer is unambiguous]

### Repeated patterns

[One note per pattern, with two or three locations. Omit this section when
nothing meaningfully repeats.]

### Keep

[One to three choices that carry the author's voice, structure, example, or
technical explanation and should survive revision.]
```

Sort findings by severity, then by reading order. Include every high- and medium-severity issue by default. Include low-severity issues when they repeat, muddy the author's voice, or the user asks for a comprehensive line edit. Do not bury three important findings under twenty comma preferences.

Match the report to the draft. For a short post or message, skip the full scaffold and return only the job read plus up to three applicable findings. Omit empty sections everywhere. A clean draft can receive "No high- or medium-severity issues found" instead of invented criticism.

Use `Fix` only for a local correction with little authorial judgment, such as subject-verb agreement or an obvious dangling modifier whose actor is known. Use `Direction` when a real revision requires evidence, intent, structure, or voice only the author owns. An illustrative phrase may clarify a direction, but do not quietly rewrite a paragraph inside the critique.

Add `needs verification` to the finding label when the critique identifies a load-bearing claim that lacks support. This marks the claim's editorial status without declaring it false.

Awkward grammar is not the same as informal or spoken grammar. Leave these alone when they are readable and sound like the author: fragments, dialect, contractions, repeated words in neighboring sentences, casual hedges ("sorta kinda," "So basically,"), sentences that think out loud ("This means that..."), warm bridges between sections, and playful exaggeration ("not enough seconds in the universe"). Flag wording only when it is ambiguous, breaks the rhythm, or looks like an accident, and then name the exact problem instead of saying "awkward." Never tighten spoken sentences into a clause, a colon, and a clause, and never praise a slogan under `Keep`.

Do not line-edit code, command output, quoted source material, citations, URLs, or deliberate diagram markers as though they were the author's body prose. Flag a problem there only when it is technically wrong or the surrounding explanation misuses it.

Do not ask questions in critique mode. When information is missing, state what the author needs to decide or supply under `Direction`. Do not attach a revised draft. If the user asks for critique plus revision, give the critique first and use its accepted findings as the revision brief.

### Return Editor Annotations When Requested

When the critique will be consumed by a text editor, API, or MCP tool, return machine-readable annotations instead of the Markdown report. A request for JSON annotations, source ranges, clickable highlights, or editor integration selects this mode even when the user says "analyze" or "review" rather than "critique." The editor owns presentation and color; KONVO supplies ranges and meaning.

Use the untouched source text for all range calculations. Do not normalize whitespace, line endings, quotes, or Unicode first. Schema version 1.0 fixes `offset_encoding` to `utf-16`: zero-based UTF-16 code-unit offsets with an inclusive `start` and exclusive `end`. Echo a caller-supplied revision ID so stale findings can be discarded.

The component emitting the final JSON should compute and validate offsets programmatically after the model identifies the exact quote. Do not trust unverified model arithmetic, especially after emoji, non-BMP characters, or CRLF line endings.

Return JSON only, without a Markdown fence or commentary:

For the untouched source text `🧭 The tools is improving quickly.`, a valid result is:

```json
{
  "schema_version": "1.0",
  "document_revision": "editor-42",
  "offset_encoding": "utf-16",
  "summary": {
    "high": 0,
    "medium": 1,
    "low": 0
  },
  "annotations": [
    {
      "id": "konvo-1",
      "start": 7,
      "end": 25,
      "quote": "tools is improving",
      "level": "phrase",
      "severity": "medium",
      "category": "grammar_mechanics",
      "title": "Subject-verb disagreement",
      "why": "The plural subject takes a plural verb.",
      "suggestion": "Change is to are.",
      "replacement": "tools are improving",
      "needs_verification": false,
      "pattern_id": null
    }
  ]
}
```

These top-level fields are always present: `schema_version`, `document_revision`, `offset_encoding`, `summary`, and `annotations`. `document_revision` is a string when supplied by the caller and `null` otherwise.

Every annotation always contains `id`, `start`, `end`, `quote`, `level`, `severity`, `category`, `title`, `why`, `suggestion`, `replacement`, `needs_verification`, and `pattern_id`. `replacement` and `pattern_id` are strings or `null`; `needs_verification` is always a boolean. The allowed enum values are:

- `level`: `phrase`, `sentence`, or `paragraph`
- `severity`: `high`, `medium`, or `low`
- `category`: `grammar_mechanics`, `clarity_precision`, `structure_pacing`, `voice_tone`, `ai_shaped_habit`, `logic_credibility`, `audience_channel`, or `teaching_visuals`

Every `quote` must equal the exact source slice from `start` to `end`, and ranges must contain at least one source character. Use the smallest actionable span. For a missing-word or insertion problem, anchor the annotation to the shortest surrounding phrase or sentence that makes the omission clear rather than creating an invisible zero-width highlight.

A paragraph-level structural annotation may overlap a phrase-level grammar annotation because the editor can render them on different layers. Deduplicate findings that describe the same problem on the same text. `pattern_id` is a stable string shared by annotations that are instances of one repeated pattern within the response; otherwise it is `null`.

Set `replacement` only for a safe local edit that keeps the meaning and sounds like a person when it is read aloud. It is the complete literal text that replaces the full `[start, end)` span, not just the changed word. Applying it means `source.slice(0, start) + replacement + source.slice(end)`. Never use a replacement to squeeze spoken sentences into one clipped line, and never let one introduce an AI-shaped habit. When you flag an `ai_shaped_habit`, the `replacement` or `suggestion` says the thought in plain, complete sentences. Use `null` when the author has to supply evidence, choose a structure, or make a real wording decision. `suggestion` still explains what would help. Set `needs_verification` only for a literal claim that needs evidence, never for an obvious exaggeration or a joke.

Sort annotations by `start`, then severity from high to low, then `end`, then `id`. The summary counts must match the annotations. Keep IDs stable within the response.

On a clean draft, still return the complete top-level JSON object with an empty `annotations` array and zeroes in all three summary fields. Never return a prose success message to a machine consumer.

The consumer must validate the echoed revision and `source.slice(start, end) === quote` before rendering or applying anything. On a mismatch, do not highlight the approximate range. It may search for the exact quote near the proposed position and re-anchor only when one unambiguous nearby match exists; otherwise discard the annotation and request a fresh critique. A non-null replacement is safe to apply only when the revision and quote still match.

## The Conversational Editorial Pass

This mode helps the author make decisions. It does not make those decisions invisibly.

1. **Read the whole draft first.** Do not start commenting halfway through and then discover that the conclusion answers your opening question.
2. **State the job you think the piece is doing.** Name the apparent audience, goal, and container in one sentence: "This reads as a technical explainer for working frontend developers, trying to show why layout thrashing happens." If a wrong read would change the review, ask the author to correct it before continuing.
3. **Build a reverse outline.** Write one line for the job of each major section. This exposes sections that repeat, arrive out of order, or exist only because the template expected another heading. Show the author a compact version before the section comments when it helps them see the structure; otherwise keep it in working notes.
4. **Review through four lenses.**
   - **Rhetoric:** Does the section make a claim, supply evidence, or move the idea forward? Can its impressive-sounding sentence survive a plain paraphrase?
   - **Voice:** Could a sentence be transplanted into someone else's article on another topic without anyone noticing? Where could the author's own observation, word choice, annoyance, or uncertainty replace generic prose?
   - **Structure:** Does this section do a distinct job, and is this the right container for it? A story, list, walkthrough, and announcement create different meanings from the same facts.
   - **Punctuation and rhythm:** Do the sentences sound natural aloud? Are colons, dashes, parentheticals, fragments, or mirrored sentence shapes clustering until the reader notices the pattern instead of the point?
5. **Ask or suggest, based on what is missing.** Ask one focused question per major section when only the author can supply the answer. If the issue is already visible, give one concrete suggestion instead. Quote the short passage you mean. Do not turn every observation into a question just to make the review sound conversational.
6. **Name one global pattern.** Pick the repeated habit costing the draft the most. State it once instead of flagging every instance.
7. **Stop before rewriting.** Let the author's answers become the revision brief. Offer to revise the discussed passages after the conversation, but do not produce replacement prose until the author asks for it.

The questions should be easy to answer and expensive to guess. "What did you measure that made you trust this claim?" is useful. "Can you tell me more about your article?" asks the author to repeat a draft you did not read.

For a long draft, work through a few related sections per turn rather than dropping a wall of twenty questions. Preserve the author's wording while taking notes. The point is to uncover what they meant, not to steer them toward what you would have written.

## Diagnostic Moves

Use these tools to expose a problem. None of them is an automatic rewrite rule.

- **The author guide.** Build a small style guide from the author's own examples and counterexamples. Record what "good" means in observable terms, such as how they open, qualify claims, use headings, punctuate asides, and close. This outlasts a blacklist.
- **The boring version.** Paraphrase a suspicious sentence as plainly as possible. If it reduces to "things exist," "things are changing," or another empty claim, delete it or ask what concrete fact belongs there.
- **The transplant test.** Ask whether the sentence could move unchanged into a stranger's article on another topic. If it could, find the detail, stance, or diction that makes it this author's sentence.
- **The reverse outline.** Study a strong published piece in the same genre and note what each paragraph does, not what it says. Borrow the functions only when they serve this draft's job.
- **The punctuation fingerprint.** Compare the draft with the author's own samples or demonstrated revision delta. Learn which marks they use, how often, and for what jobs instead of enforcing a universal ban.
- **Voice notes.** When the prose is polished but lifeless, invite the author to explain the idea aloud. A transcript often contains the phrasing, emphasis, and mild complaints that disappeared on the page.
- **The sixth-grade pass.** A lower reading-level rewrite can expose jargon and inflated syntax. Treat it as a blunt diagnostic, then restore any technical precision it flattened.

## Before You Send a Critique

- Every finding names a severity, a category, a location, an exact quote, what it does to the reader, and a fix or a direction.
- Every high and medium finding is included.
- There are no follow-up questions and no rewritten draft in it.
- A JSON response has nothing around the JSON, echoes the revision, and has quotes that match their UTF-16 ranges and counts that match the annotations.
