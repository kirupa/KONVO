# Where Kirupa Sounds More Human Than KONVO

This document compares articles generated with the KONVO skill against Kirupa's own writing on kirupa.com. It also records the measured gaps and the skill revisions made to close them.

## How This Was Measured

**Kirupa's writing.** The pristine July 2026 backup of kirupaWWW (taken before any Nightowl edits) was parsed into prose, headings, images, code, lists, and tables. Authorship comes from each page's byline. Guest tutorials from senocular, ilyas usal, and others were excluded.

- **Primary reference: book-era DSA (23 articles).** These are the data structures and algorithms tutorials that became Kirupa's algorithms book: arrays, Big-O, linked lists, trees, binary trees, BSTs, heaps, hashtables, tries, graphs, recursion, Fibonacci, linear and binary search, traversal, DFS/BFS, plus bubble, insertion, selection, merge, and quicksort. Per Kirupa's direction, every target number in the skill comes from this set.
- **Secondary reference: the 28-year archive (436 articles).** This is every Kirupa-authored tutorial of 300+ words that was listed in the 2014 to 2020 sitemaps (so it is pre-AI), plus the DSA set. It covers the Flash era through HTML5 and React. A line ("AI assistant or robotic overlord...") that was appended to old pages after 2024 was stripped.

**Generated writing.** Each run, four independent writer agents read only that run's copy of `SKILL.md`. They had no web access, could not see kirupa.com, and could not see the metric. Each wrote one kirupa.com tutorial with placeholder image markers. The topics were the same every run: closures, event capturing and bubbling, linked lists, and heaps. Kirupa has his own article on each of these topics.

**The 39 features, grouped into six dimensions:**

| Dimension | Features |
| --- | --- |
| Tone and voice | we, you, and I rate; contractions; questions; exclamations; parentheses; em dashes; spaced hyphens; spoken hinges; AI vocabulary; AI constructions; And/But/So sentence starts; bold; ellipses; ALL-CAPS emphasis |
| Sentence length | median, IQR, within-paragraph SD, percent of sentences of 5 words or fewer, percent of 30 words or more |
| Paragraph spacing | sentences per paragraph, percent single-sentence paragraphs, median paragraph words, percent of paragraphs ending in a colon, percent Title Case headings |
| Visual pacing | images per 1k words, code blocks per 1k, all visual breaks per 1k, median and p90 prose words between breaks, percent of visuals introduced by a colon, headings per 1k, lists per 1k |
| Length | total prose words, intro words before the first heading |
| Word choice | Burrows' Delta over Kirupa's 120 most frequent function words (topic-neutral authorship fingerprint) |

**The likeness score.** For each dimension, an article's robust distance from Kirupa's median is compared against the distances of Kirupa's own articles. An article as typical as Kirupa's median article scores 100 on that dimension. An article that is more atypical than 90 percent of his own articles scores 20. Overall likeness is the mean of the six dimensions, normalized so that Kirupa's own average article is 100%.

## Situations Where Kirupa's Writing Sounds More Human

Each situation below names what Kirupa does, what the generated article did instead, the measurement where one exists, and the revision that addressed it.

### 1. He doesn't invent a cast of characters

- **Kirupa:** "Below we have an example of a linked list we are using to store the letters A through E:" The data is the example. His heap uses plain numbers, and his only "character" is the number itself ("Good job, 36!").
- **AI (run 0):** "Remy runs the host stand at a busy restaurant... Priya sits in chair 0, Marcus in chair 1, Tomás in chair 2... a guest named Dev walks in with a reservation." For heaps it was "Mabel runs the support desk for a small web hosting company," and for closures, "We have a frog named Pip."
- **Why it reads as generated:** it is a story built around the concept rather than the concept itself. That costs about 1,000 words and needs a reader to translate the story back into nodes.
- **Fix (rev 1):** named characters are only for simulations and games. Data structure tutorials use the data.

### 2. He walks straight in instead of staging failed attempts

- **Kirupa:** a two-paragraph intro, "Onwards!", then "Meet the Linked List" and the diagram.
- **AI (run 0):** "Attempt 1: A variable inside the function," "Attempt 2: A global variable," "Trying the obvious approaches," and "Before reading on, take a few seconds and think about how Remy could..."
- **Fix (rev 1):** walk into the mechanism with a concrete example and mention the simpler alternative in a sentence or two.

### 3. His articles are about half as long

- **Measured:** book-era prose median is 1,561 words (IQR 1,119 to 1,858). The AI averaged 3,472 words in run 0, then 1,966, 1,903, and so on.
- **Fix (rev 1):** an explicit length band, with the instruction to teach one mechanism and defer the rest.

### 4. A picture after almost every step

- **Kirupa (heap):** "We now want to insert node 10. We add it to the bottom level of our heap on the first leftmost available spot: [image] Our 10 value is less than the parent value of 13, so this is a valid heap structure... The next number we want to add is 5... [image]"
- **Measured:** about 9.8 images per 1k words and a visual break every 65 words. The AI had 4.6 images per 1k and a median 104 words between breaks in run 0.
- **Fix (rev 1):** "Pictures, constantly," and the skill's old "four to six images per thousand words" target was replaced with the measured density.

### 5. "Our heap," not "the heap"

- **Kirupa:** "our heap," "our 24 node," "our click event," "our linked list's primary job." `our` appears 21 times per 1k words. The AI used it 7 times per 1k in run 0.
- **Measured:** `we/our/us` at 68 per 1k words for Kirupa vs. 34 for the AI in run 0, while the AI used "the" at 78 per 1k vs. his 54.
- **Fix (rev 1):** narrate as a shared build.

### 6. He narrates ahead in the future tense

- **Kirupa:** "we will learn all about it in the following sections," "This will make more sense by walking through some more insertions," "The next number we want to add is 5."
- **Measured:** `will` at 7.2 per 1k words for Kirupa vs. 0.6 for the AI. The AI narrated in the past tense instead ("was" at 2.2 vs. 0.35, "after" at 3.2 vs. 0.45).
- **Fix (rev 1 and rev 3).**

### 7. Fewer contractions than a model "being casual"

- **Kirupa:** "It is called bubbling up," "We are done!", "we are going to," mixed with "we'll" and "it's."
- **Measured:** 12 contractions per 1k words. The AI used 23 per 1k in run 0, because the skill told it to "use contractions."
- **Fix (rev 1):** a human rate. Contracting everything reads as performed casualness.

### 8. He parrots nothing, but the AI parroted the skill

These are phrases the skill uses as examples, compared with their use across all 23 of Kirupa's book-era articles:

| Phrase | AI run 0 (4 articles) | Kirupa DSA (23 articles) |
| --- | --- | --- |
| "...has a name, and it's called" | 7 | 0 |
| "Take a mental snapshot / note" | 3 | 0 |
| "Do you know why?" | 3 | 0 |
| "What's noteworthy is that" | 4 | 0 |
| "go one level deeper" | 2 | 0 |
| "...is something we will explore in a future tutorial!" | 5 of 8 endings | 1 |

- **Fix (rev 1 and rev 3):** every quoted example in the guide is an illustration, not a template.

### 9. He asks the obvious question once, not in rapid fire

- **Kirupa:** "Now, is 24 less than the parent value of 10? The answer is No. So, we swap the parent and child..." When several checks pass, he says so in one sentence: "Our 10 value is less than the parent value of 13, so this is a valid heap structure."
- **AI (run 1, after being told he asks checks out loud):** "Is 50 bigger than 30 and 40? Yes. Is 30 bigger than 10 and 20? Yes. Is 40 bigger than 35 and 15? Also yes."
- **Measured:** questions were 6.4% of sentences in run 1 vs. Kirupa's 2.3%.
- **Fix (rev 2):** once per decision, with about one question in every 40 sentences.

### 10. His sentences breathe, and his short ones are spoken beats

- **Kirupa:** median 16 words, with 8% of sentences at 30+ words: "This is a detail that we'll highlight when talking about performance in a little bit, for a balanced binary tree avoids the problems where we end up with a long chain of nodes that cause poor performance." His short sentences are "Nope.", "We are done!", "It's example time.", "We start at the root."
- **AI:** in run 1, choppy, with a 14-word median and 3.6% long sentences. Told to lengthen, run 2 dropped the short beats entirely (2.4% vs. his 5.8%).
- **Fix (rev 2 and rev 3).**

### 11. His small words are different

- **Kirupa leans on:** "This is / This means / At this point," "we are going to," "there are a bunch of," "looks as follows:", "known as," "as part of," "all of the," "we have seen," "learn more about."
- **AI leaned on:** "its," "then," "after," "was," "only," "every," "one."
- **Measured:** this is the function-word Burrows' Delta (the Word choice dimension), which was the slowest dimension to move.
- **Fix (rev 3):** a "His small words" section.

### 12. Code arrives late and whole

- **Kirupa (DSA):** teaches with pictures, then gives one or two complete code blocks near the end (1.5 per 1k words). In his closures article, he re-shows the same `stopWatch` block four times, pointing at a different line each time.
- **AI:** a snippet after every step (4.8 per 1k in run 1).
- **Fix (rev 2).**

### 13. Ellipses as spoken pauses

- **Kirupa:** "...and the inner function gets returned," "...which is simply 100," "It totally is...and all the good and bad performance characteristics that it implies," "So...yeah!" Ellipses appear in 61% of his archive articles. The skill never mentioned them.
- **AI (run 0):** 0.06 per 1k.
- **Fix (rev 1 and rev 2).**

### 14. Title Case headings

- **Kirupa:** 146 of 158 book-era headings are Title Case ("Meet the Heap," "Who Cares?", "Event, Interrupted").
- **AI (run 0):** sentence case, because the skill said "sentence case by default."
- **Fix (rev 1).**

### 15. Personal, real-world openers

- **Kirupa:** "If you are anything like me, you probably have a bunch of ideas and too little time to act on them," followed by a Trello screenshot. Elsewhere: "Linked lists are pretty sweet." "Below is a famous example popularized by xkcd:"
- **AI (run 0):** "A lot of problems only ever care about one item..." This is an abstract claim, not a person.
- **AI (run 1, after rev 1):** "I keep a sticky note on the edge of my monitor that is supposed to be my to-do list," which is much closer.

### 16. Jokes that use real culture and fake-outs

- **Kirupa:** "here is what a typical heap looks like, as illustrated by Will Elder from issue #5 of MAD magazine from 1952: [comic] Oops! Wrong visual." Also: "Like some sort of an energetic bunny for a battery company whose trademarked name I probably can't mention here." And: "I will put on my investigative glasses, a top hat, and a serious British accent."
- **AI:** cartoon `[Levity:]` gags of personified boxes ("a Remove button throwing its arms up"). They are pleasant, but generic.

### 17. Honest admissions and tiny exaggerations

- **Kirupa:** "I don't know why one would ever want to do this, but if you ever do, you now know what needs to be done." Also: "In my nearly 105 years of working with JavaScript, these five things were all I was able to come up with." And: "This kinda sorta maybe affects the code we write."
- **AI:** confident and complete. Every caveat is anticipated and handled up front.

### 18. Made-up words and playful register

Kirupa writes "fun functiony things," "bestest," "formalness," "really REALLY slowly," "a boatload of situations," "The 411 is that...," and "To get all mathy on us." The AI used none of these.

### 19. Endings with personality

- **Kirupa:** "Ok! It is time to wrap things up." / "Phew!" / "Alright, my leaf-loving friends..." / "And with that, you are free to go and use your newfound knowledge to sort all sorts of things really REALLY slowly. If you want to learn about a fast sorting algorithm that leaves bubble sort behind in the dust, you really should become friends with quicksort." / "What's not to love about heaps?"
- **AI (run 0):** "What makes this work so well is that both rules can be repaired by walking a single path... In a future tutorial, we'll look at..." This is the skill's template, almost word for word.
- **Fix (rev 3).**

### 20. Rough edges (noted, not imitated)

Kirupa's prose has the occasional slip: "All of this should probably a review," "If there is only thing you take out of all of this," "a bunch elements," and "constant O(n) time." These are part of why it reads as human, but the skill correctly refuses to add errors on purpose. Some of the book-era conclusions also contain words his older writing never used ("Moreover," "crucial," "This performance superpower"). Those are kept in the reference because Kirupa named this set as his most representative writing.

## Rules in the Skill That Contradicted His Writing

| Skill rule (before) | What his writing shows | Change |
| --- | --- | --- |
| Headings in sentence case by default | 92% Title Case | Title Case for Kirupa |
| "Use contractions" | 12 per 1k, with plenty of "it is" and "we are" | human rate |
| Never use "for" to mean "because" | appears in 19% of his archive articles ("for a min heap is just the opposite") | allowed when spoken |
| Give recurring actors human names | DSA tutorials have none | only for simulations and games |
| 4 to 6 images per 1k words | about 10 per 1k in book-era tutorials | measured density |
| Show failed approaches before the real one | rarely does in DSA | optional, one or two sentences |

## Progress Per Run

![Likeness per revision](likeness_progress.png)

Each run is four articles (closures, bubbling, linked lists, heaps), and each article is written by an independent agent that sees only that run's `SKILL.md`. Likeness is shown against the book-era DSA reference, which is the primary target, and against the full 28-year archive.

| Run | Skill revision | Likeness (DSA) | Likeness (28-yr) | Tone | Sentences | Paragraphs | Visuals | Length | Word choice | Avg prose words |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | original KONVO | **46.0%** | 79.7% | 70 | 100 | 0 | 31 | 42 | 3 | 3,472 |
| 1 | + measured fingerprint, no invented characters, Title Case, contraction rate, image density | **81.6%** | 100% | 100 | 61 | 100 | 69 | 100 | 17 | 1,966 |
| 2 | + sentences that breathe, connective phrases, one check per decision, code arrives late, lists | **85.4%** | 100% | 100 | 68 | 100 | 87 | 100 | 17 | 1,903 |
| 3 | + short spoken beats, his small words, real closers, no "future tutorial" | **90.6%** | 100% | 100 | 76 | 94 | 100 | 100 | 34 | 1,974 |
| 4 | + verbatim calibration excerpt, Count Before You Deliver table | **93.9%** | 100% | 100 | 100 | 100 | 87 | 100 | 41 | 1,897 |
| 5 | + code density for language tutorials, real cultural references, parentheses and And/But/So rows | **99.3%** | 100% | 100 | 100 | 100 | 100 | 100 | 42 | 1,920 |
| 6 | + `will`, `which`, and `our` corrections | 92.6% | 100% | 100 | 89 | 39 | 100 | 100 | 58 | 1,980 |
| 7 | + split paragraphs harder | 92.7% | 100% | 100 | 100 | 28 | 100 | 100 | 51 | 1,857 |

**Replicates.** With four articles per run, scores move by about five points from noise alone. Revisions 5 and 6 were each run a second time:

| Revision | Batch A | Batch B | Pooled (8 articles) |
| --- | ---: | ---: | ---: |
| 5 | 99.3% | 100.0% | **99.7%** |
| 6 | 92.6% | 95.4% | 94.0% |

Revision 6 nudged word choice up (52 → 58), but its future-tense push kept producing longer paragraphs, and paragraph spacing fell in both batches. Revision 7 overcorrected in the other direction. **Revision 5 is the final skill.**

**Holdout check.** Stacks and Queues were never used during tuning. With the original skill they scored **40.4%**. With revision 4 they scored **100%**. The rules generalize to new topics rather than memorizing the four test articles.

**For scale.** Kirupa's own articles on the same four topics score **77%** against the book-era reference. His 2013 closures article scores 33%, his 2019 bubbling article 75%, and his book-era heap and linked list articles 100%. His style has drifted over 28 years, and the generated articles now track the book era more tightly than his older work does.

## What Is Still Not 100%

- **Word choice (52% pooled for rev 5; Kirupa's own same-topic articles score 73%).** Function words are the hardest signal to steer with instructions. The model still writes "which," "up," "back," "one," and "on" more than he does, and "will," "are," "be," "this," and "how" less. Pushing harder (rev 6) moved this number but broke paragraph rhythm.
- **Humor depth.** The generated jokes are now real references (The Amazing Race, a pile of laundry called a heap), but none reach his fake-outs ("Oops! Wrong visual.") or his "nearly 105 years of working with JavaScript" absurdity. The metrics cannot see this. It shows up only in reading.
- **Rough edges.** His typos and small slips ("All of this should probably a review") are part of why his prose reads as human. The skill deliberately does not imitate them.
- **The metric is a proxy.** It measures rhythm, structure, and word habits. It cannot judge whether a joke lands or whether the teaching order is the one he would pick, so treat 100% as "statistically indistinguishable on these 40 features," not "Kirupa wrote this."

## Published Articles, December 2026

The tuning above measured drafts written in a clean test setup. This section measures what actually shipped. In December 2026, several KONVO-written kirupa.com articles were flagged as AI-written by readers and detectors, so we scored every AI Fundamentals article on the live site with `evaluate_pages.py` and compared their phrasing with Kirupa's tutorials using `phrase_rates.py`.

**Likeness dropped once the skill left the test setup.**

| Set | Articles | Likeness vs. book-era DSA | Likeness vs. 436-tutorial archive |
| --- | ---: | ---: | ---: |
| Test drafts, revision 5 (above) | 8 | 99.7% | |
| Published before the fingerprint (to Nov 30) | 96 | 52.6% | |
| Published after the fingerprint (Dec 1 to 11) | 19 | 47.6% | 93.0% |

Against the broad archive, the published articles look like Kirupa's older writing. Against the book-era tutorials, which are the target, they miss on the same dimensions the tuning had fixed:

| Feature | Published (Dec) | Kirupa (DSA median) |
| --- | ---: | ---: |
| Paragraphs ending in a colon | 38% | 57% |
| Visual breaks per 1k words | 7.1 | 12.0 |
| Longest prose stretches (p90 words) | 349 | 183 |
| `we` / `our` / `us` per 1k words | 31 | 69 |
| Spoken hinges per 1k words | 4.6 | 10.1 |
| Median paragraph words | 45 | 37 |
| Intro words | 187 | 116 |
| Contractions per 1k words | 17 | 12 |
| Prose words | 2,394 | 1,561 |

All 19 December articles were out of range on at least seven fingerprint rows when run through `scripts/voice_check.py`. The likely cause is that the Count Before You Deliver step was done by eye or skipped. The skill is more than 40,000 tokens long, and its numeric targets sit deep in the file, competing with every other instruction in a long publishing session.

**Series crutches.** Across all 115 articles, a handful of phrases appear in a third to a half of them and in none or almost none of Kirupa's 23 book-era tutorials: "each one" (55% vs. 0%), "comes from" (54% vs. 0%), "every one of" (41% vs. 0%), "none of," "a real," "at the time of writing," "the job," "kind of," "shows up," "on its own," "the whole," and "is called" (84% vs. 17%). His own signatures went missing in the other direction. "The following" or "as follows" appears in all 23 of his tutorials and in 33% of the AI articles, at a fourteenth of his rate. "Let's," "all of," "a bunch of," "go ahead," and his goofy words (kinda, sorta, ginormous, rathole) fell to between a quarter and nearly none of his rate.

**Word predictability does not explain the flags.** A common theory is that detectors catch AI text because the model always picks the most likely next word. We checked that with a local model (Qwen3-4B-Instruct, via MLX), scoring the first 1,400 words of each article:

| Set | Articles | Median perplexity | Tokens that were the model's top guess |
| --- | ---: | ---: | ---: |
| Kirupa, book-era DSA | 23 | 8.6 | 51.3% |
| Kirupa, archive sample | 40 | 11.4 | 48.5% |
| Published before the fingerprint | 30 | 19.3 | 43.3% |
| Published after the fingerprint | 19 | 23.6 | 40.2% |
| Test drafts (runs 5 and holdout) | 6 | 7.6 to 7.9 | 52% to 54% |

The published articles are less predictable word to word than Kirupa's own tutorials, probably because their topics (agents, tokens, a fictional bakery) are newer and more specific than arrays and heaps, which the model has seen many times. Commercial detectors are trained classifiers, not perplexity thresholds, and their training data includes model writing that imitates a style. A draft the model writes from scratch can match every row here and still be flagged, and the flag is correct about where the words came from. Pushing perplexity around would be score-gaming, which the skill rules out.

**Revisions.**

- `scripts/voice_check.py`: a standard-library checker that measures a Markdown draft the same way `konvo_style.py` does (`test_voice_check.py` keeps the two in agreement), prints each fingerprint row with Kirupa's 10th to 90th percentile band, and lists crutch phrases with line numbers and missing signature phrases.
- `SKILL.md`: Count Before You Deliver now runs the checker and records the published-article gap; a new Crutches and Signatures (Measured) section carries the two tables; a new Why a Matching Fingerprint Still Gets Flagged section separates voice from provenance; and Start From the Author's Own Words makes the author's voice memo, notes, or stories the spine of a draft when they supply them.
- `evals/konvo/regression-checks.yaml`: `konvo_reg_076` (measured crutch phrases).

## Splitting the Skill, December 2026

By this point `SKILL.md` had grown to about 34,000 words, and it held the rules for articles, critiques, social posts, email, and figures in one file. Writers using it told us that some phrases were recommended in one section and banned in another, that ranges disagreed, and that they merged and split paragraphs only to hit the checker's percentages.

We split it. `SKILL.md` is now a drafting guide of about 1,500 words. It asks the writer to read Kirupa's quicksort and Bloom filter articles first, plan the pictures, and only then write. The critique, revision, short-form, figure, and voice rules moved to `references/`, and each file is opened only when the job needs it.

**The test.** We wrote three articles Kirupa has never published (Huffman coding, union-find, and topological sort) with the old skill and with the new one. Kirupa's trie article went into the pile as a control. Two readers per round scored the seven articles without knowing where any of them came from. The readers were AI models. Seven criteria covered teaching (35 points) and one covered voice (5 points).

| Round | Set | Total (of 40) | Teaching (of 35) | Voice (of 5) |
| --- | --- | ---: | ---: | ---: |
| 1 | New guide, first version | 35.3 | 32.0 | 3.3 |
| 1 | Old skill | 33.3 | 29.5 | 3.8 |
| 1 | Kirupa's trie article | 31.3 | 26.3 | 5.0 |
| 2 | New guide, revised | 35.3 | 32.1 | 3.2 |
| 2 | Old skill | 30.7 | 28.2 | 2.5 |
| 2 | Kirupa's trie article | 31.0 | 26.0 | 5.0 |

The first version of the new guide taught better and sounded less like Kirupa than the old skill did, so we revised it for voice and wrote three new drafts. Different readers scored round 2, and they gave the same old-skill drafts lower voice scores than the round 1 readers did. Compare sets within a round, not across rounds.

**What is still missing.** Both round 2 readers picked out Kirupa's article right away and gave the new drafts between an 11% and 17% chance of being his. The drafts share habits that his two reference articles don't have: a promise in the intro that the reader could do this with pencil and paper, a tidy paragraph of limitations in every conclusion, a "known as" label after most demonstrations, data that has feelings, and endings that call back to the opening joke. We did not turn these into rules, because adding a rule for every disliked phrase is how the skill got to 34,000 words.

**Limits.** There is one draft per topic and method, the same people wrote the guide and the scoring criteria, and all three topics are algorithms. The new drafts also run 1,890 to 1,950 words, which is at the top of Kirupa's range or just over it.
