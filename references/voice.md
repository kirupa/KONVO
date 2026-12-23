# Voice

Use this file when a passage sounds generated and you want to know why, or when you are
checking a finished draft against how Kirupa writes. Don't draft from it. A draft written
to satisfy a list comes out stiff, and the two articles in
[SKILL.md](../SKILL.md#1-read-two-articles-first) teach the voice better than a list can.

If you are writing for someone else, their own pieces replace the numbers here. The
sections on slogans, dressed-up facts, and invented habits still apply.

## What Kirupa's Writing Measures

These come from 23 data structures and algorithms tutorials that he wrote by himself. The
middle column is where eight out of ten of them fall. Quicksort and Bloom filter each miss
a few rows, so a row that is a little off is fine. Look into a row that is far off.

| What | Usual range | What it looks like |
| --- | --- | --- |
| Pictures per 1,000 words | 6 to 12 | nearly every step has one |
| Paragraphs that end in a colon | 52% to 63% | "Our array will look as follows:" |
| One-sentence paragraphs | 17% to 39% | mostly those colon handoffs |
| Median sentence | 15 to 18 words | a full thought with its reason |
| Sentences of 30 words or more | 3% to 12% | a condition and what follows from it |
| Sentences of 5 words or fewer | 3% to 8% | "We are done!" "Good job, 36!" |
| we, our, us per 1,000 words | 43 to 87 | our array, our 24, our code |
| you, your per 1,000 words | 1 to 10 | mostly when the reader does something alone |
| will, going to per 1,000 words | 8 to 15 | "we are going to compare" |
| Contractions per 1,000 words | 9 to 16 | "it is" sits right next to "it's" |
| Asides in parentheses per 1,000 words | 2 to 6 | "(aka the pivot)" |
| Bold words per 1,000 words | 4 to 16 | a new name, or the value we are moving |
| Questions | up to 5% of sentences | one for a real decision |
| Exclamation points | 1% to 8% of sentences | a real reaction |
| Bulleted lists per 1,000 words | 1 to 5 | rules, outcomes, properties |
| Em dashes | 0 | parentheses, a comma, or a spaced hyphen |

`scripts/voice_check.py` counts all of this for you. A draft can land inside every range
and still teach badly. In a blind test in December 2026, drafts tuned to these numbers
taught worse than drafts written from a short guide and the two articles. Run it once, look
at what is far off, and go back to reading.

Some words are his, and drafts tend to drop them: "as follows" and "the following" before
a picture, "let's," "all of," "a bunch of," "just," "really," "pretty," "simply," and
"for example." A silly word such as "ginormous" or "bestest" appears once in a while. Use
them where he would. Don't sprinkle them in to reach a count.

Other phrases keep turning up in generated articles and almost never in his: "each one,"
"every one of," "none of," "comes from," "a real," "the job," "kind of," "shows up," "on
its own," "the whole," "pile of," "lands," "nobody," "everybody," "by hand," and "at the time of
writing." One of them is harmless. Several in one piece are a pattern.

## How He Walks Through Something

Generated writing packs what happened, what it means, and why it matters into one tight
sentence, and then adds a punchy line. Kirupa says those things in the order he would say
them at a whiteboard, even when it takes more words:

- Packed: "Every open cell now carries its distance from Zorb, and the destination says 6.
  Six is not a guess."
- His: "Every open cell on the grid now has a number that tells us how many steps away it
  is from Zorb. Our destination has a number of **6**. This means that our destination is
  6 steps away, and there is no shorter way to get there."

He also does these:

- **He repeats the noun.** "Our middle element" stays "our middle element." He doesn't
  switch to "the midpoint" and then "the pivot value" for variety.
- **He asks the obvious question and answers it.** "Is 24 less than the parent value of
  10? The answer is No."
- **He wanders off and comes back out loud.** "Let's talk about this for a brief moment...
  OK, where were we?"
- **He connects the big parts.** Before the code, he says what we just did and what we are
  about to do.
- **He tells the reader what to try.** Then he says what they will see, in a separate
  sentence.
- **He admits things.** Something is confusing, a bit meh, or rarely useful, and he says so.
- **He jokes about himself, us, and the situation.** The data gets a line like "Good job,
  36!" about once in an article, and plenty of his articles skip it.
- **He wraps up without a punchline.** "Ok! It is time to wrap things up." Then he says what
  we learned and where it falls short, and sends us off to relax or to read the next thing.

## Edit The Writing, Not The Detector Score

Judge a passage by whether the reader can follow it and trust it. An AI detector can point
at a spot worth rereading, and that is all it is good for. Never add typos, odd synonyms,
or hidden characters to change a score, and never promise one. A detector that flags a
generated draft is right about where the words came from, no matter how closely the numbers
above match.

Two quick tests find most weak sentences:

- **The boring version.** Say the sentence again in five plain words. If the plain words
  are clearer, use them. If nothing is left, delete it.
- **The transplant.** Could the sentence move into someone else's article about another
  topic without anyone noticing? Replace it with something only this piece could say.

### Sentences That Rate or Announce

Some sentences only tell the reader that something nearby is important or clever. Delete
one, and nothing is lost.

- "This little function is doing a lot of quiet work."
- "Take a moment to appreciate that."
- "Here's the thing:" "The secret is" "That second case matters."
- "The name is the part that sticks around." "That second row is where the real savings
  are."

The last two are the sneaky kind. They name a part of the example and give it a grade. Say
what is there and what it means instead:

- Before: "The name is the part that sticks around."
- After: "The name `--bodyText` never changes. Whether we are in light mode or dark mode,
  our page asks for the same name, and only the value behind it is different."

If a sentence would work as a heading for its own paragraph, it is probably one of these.
A short reaction after the reader has seen something work ("Pretty cool, right?") is fine
once in a while.

### Slogans

Never write one, anywhere. That covers the text, headings, TL;DR, figure labels, callouts,
slides, speaker notes, narration, posts, and pull request titles. A slogan sums something
up in a short, quotable phrase, and it usually leaves out who does what.

| Slogan | Plain sentence |
| --- | --- |
| "Four pairs of numbers, any size world." | "Those four pairs describe every connection on a map of any size." |
| "Six agents, one habit." | "All six agents start from the same briefing." |
| "Proof before patches." | "Our Reproducer proves the bug before Jules fixes it." |

If the phrase would fit on a billboard or a mug, rewrite it with a person and a verb in it.
A heading names its topic or asks the reader's question. A pun is welcome when it still
names the topic. "We are done!" is a reaction, so it is fine.

### Plain Facts Dressed Up as Scenes

- Before: "Design questions have a habit of turning into a line outside the design team's
  door."
- After: "The bottleneck is a designer's time. Every new page needs a designer to look at
  it, and we only have one."

The reader has to turn the line, the door, or the gate back into the fact, and has to do it
again every time the article mentions it. An example or an analogy that teaches how
something works is different, and it is welcome.

### Sentence Shapes That Pile Up

Any of these can be fine once. Look for the second and third one.

- **Neat contrasts.** "It's not about speed, it's about clarity." "It is a decision, not a
  bug." Say the half you mean.
- **Order and result.** "Swap `shift` for `pop` and you have depth-first search." Use "if"
  or "when," or split it into what we do and what we see.
- **Fragments that act like stage directions.** "Now the search itself." "Six moves,
  exactly as promised." Give the sentence a subject and a verb.
- **Threes.** "Skip the walls. Skip the edges. Skip the visited." The same goes for
  announcing a count first ("Two collections do all the work").
- **A clever last line** on paragraph after paragraph. End on what happened.
- **Tails that end in -ing.** ", highlighting the need for..." and ", ensuring that..."
  Cut the tail, or make it a sentence with a reason in it.
- **Things that act like employees.** "The stylesheet handles the rest." Say what we do
  with the stylesheet.
- **Fancy stand-ins for "is" and "has."** "Serves as," "stands as," "boasts," "features."
- **Fake ranges and borrowed authority.** "From startups to enterprises." "Experts argue."
  Name the ones you mean.
- **Previews and recaps in every section.** One recap at a big turn is plenty.
- **A pep talk at the end.** "The future looks bright." Stop one sentence sooner.
- **"Not only... but also," "In conclusion," "This article will explore."** Start with the
  thing itself.

### Invented Reading Habits

"Karpathy's description is the one I keep coming back to" claims a history that the writer
doesn't have. Say who said it, when, and about what. Then say what the quote adds. Don't
make up a memory, an experiment, or an opinion for the author either.

### Words to Swap Out

Use one of these only when you mean it literally, such as an ecosystem with otters in it:

- **Verbs:** delve, leverage, underscore, harness, foster, utilize, facilitate, streamline,
  bolster, showcase, embark, elevate, empower, unleash, unlock, garner, resonate,
  revolutionize, navigate, illuminate, exemplify, enhance, boast
- **Nouns:** tapestry, landscape, realm, ecosystem, paradigm, synergy, testament, beacon,
  journey, interplay, intricacies, myriad, plethora, endeavor, trajectory
- **Descriptions:** pivotal, crucial, seamless, robust, vibrant, intricate, meticulous,
  nuanced, transformative, game-changing, groundbreaking, unparalleled, multifaceted,
  profound, comprehensive, holistic, innovative, timeless, ever-evolving, thus, hence, indeed
- **Filler:** "it's important to note," "in order to," "due to the fact that," "at its
  core," "when it comes to," "that being said," "a key takeaway," "a deeper understanding
  of," "let's dive into," "furthermore," "moreover"

Watch for these when several of them cluster: essential, critical, key, powerful, dynamic,
quiet, framework, insight, impact, potential.

### Formatting

- Headings are in Title Case for Kirupa and kirupa.com. For someone else, copy what they do.
- Straight quotes and straight apostrophes.
- No em dashes in Kirupa's voice. In someone else's draft, keep the ones they clearly like.
- List items are plain sentences. Bold labels are for performance notes and for pages that
  people scan, the way quicksort does it.
- Bold a new name or the value we are working with. A paragraph with four bold phrases has
  none.
- No emoji as bullets or in headings.
- No leftovers from a chat ("Certainly!", "I hope this helps"), no unfilled blanks, and no
  tracking codes in links.

## Names

Most examples don't need people. Use the data, a real object, or us. When the example
really does have someone who comes back, give them a name.

For Kirupa, an invented person gets an ordinary American or British name (Sally, Doug,
Maggie, Oscar), with a Japanese name now and then (Kenji, Hana). Don't use Indian names or
names from other languages, and skip Emily and Sarah, because generated text uses them
constantly. A famous name from a movie or a comic is fine when it is funny. Real people
keep their real names.

## Start From the Author's Own Words

A piece sounds most like its author when more of it is theirs. When they give you a voice
memo, notes, a story, or an opinion, build around their sentences. Fix the order before you
touch the wording. When you hand over the draft, tell them which paragraphs have none of
their words in them.

If they gave you nothing, ask once and then write anyway. Don't invent the missing story.
Point at the two or three spots where one of theirs would help the most, such as the
opening, the honest limitation, or the goodbye.

## Say Who Wrote It When It Matters

Keep or add a disclosure when a school, an employer, a publisher, or a law asks for one, when
the reader is paying for a person's own words (a memoir or a testimonial), or when
automation would look like many separate people. Otherwise, don't guess at who wrote
something from its punctuation.
