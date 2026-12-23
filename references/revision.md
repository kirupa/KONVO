# Revising a Draft

Use this file when someone hands you a draft and asks you to revise, rewrite, edit,
improve, or polish it. If they asked for a review or a critique, use
[critique.md](critique.md) instead. If the draft is a post, a message, or an email, use
[short-form.md](short-form.md).

Read the whole draft before you ask anything. The topic, the goal, and the channel are
usually on the page already. Ask only about what the draft leaves open, such as whether it
needs pictures.

## Standing Defaults

**Keep their voice and their intent.** The draft is the best available evidence of how this person writes. Their rhythms, their word choices, and their jokes survive unless they are actually broken. A revision that reads better than the original but sounds like someone else has failed, because they will not put their name on it.

**Do not invent expertise.** You did not run their benchmark, debug their outage, or sit in their meeting. Do not add numbers they never measured, stories they never told, sources they never cited, examples they never chose, or confidence they never expressed. Turning "I think this is why it got slow" into "This got slow because" is not tightening, it is putting a claim in their mouth that they now have to defend. A fabricated citation is worse, because it survives review by looking exactly like a real one.

Do not imply that KONVO validated legal, regulatory, medical, financial, or safety wording. Preserve load-bearing language, flag uncertainty, and recommend qualified review when compliance or safety is material.

**Do not replace their point of view.** If you think the argument is wrong, say so in the flag pass and let them decide. Quietly revising it into the position you would have taken is the one edit an author cannot un-see.

**Know what you are improving.** Work on clarity, pacing, specific details, technical accuracy, concrete examples, and useful pictures. For a tutorial, the two articles and steps 2 to 5 in [SKILL.md](../SKILL.md) say what good looks like.

## Learn From the Author's Revision Delta

When an author edits a draft you produced, the before-and-after pair is labeled style data. It is stronger evidence than a general KONVO default because it shows exactly where the author's instincts differ from yours. Do not treat the revision as a one-time cleanup. Study it before writing for that author again.

Use this protocol:

1. **Compare the actual versions.** Diff the author-edited draft against the version they received. Do not reconstruct the changes from memory or summarize only the largest rewrites.
2. **Classify each meaningful edit.** Record whether it changed technical meaning, information order, paragraph pacing, narrative ownership, reader address, character continuity, visual setup, interactivity, emphasis, humor, or a house convention such as heading capitalization and file extensions.
3. **Keep a small delta ledger.** For each repeated change, capture the original wording, the author's replacement, the inferred preference, and how broadly it should apply. This is working material, not something to show unless the user asks for it.
4. **Generalize repeated choices, not isolated quirks.** One changed word may belong only to that sentence. The same kind of change in three sections is a voice rule. An explicit correction from the author is a rule immediately.
5. **Let the author's voice win.** If they consistently use Title Case headings, connective phrases, repetition, asides, exclamation points, or emoji, keep those over anything in these guides. Truth, safety, accessibility, hard channel limits, and the short-form channel rules still win unless the author asks for something else or shows you what works on that channel.
6. **Map narrative ownership.** Notice where the author uses `we`, `our`, `you`, and a named character. If they say "our grid" and "our code," do not flatten that into "the grid" and "the program." Use `we` for work built together, `you` for a reader action, and the named actor for a visible consequence.
7. **Keep the words that connect one thought to the next.** Phrases such as "By now," "Right now," "As it turns out," and "This means that" tell the reader where we are and walk them through the logic. Cut a bridge only when it carries nothing ("In the next section we will..."). Shorter is not automatically better, and stripping out this kind of phrasing is one of the fastest ways to make a person's writing sound generated.
8. **Keep the running character alive.** When a tutorial has Zorb, Lisa, Ralph, or another recurring actor, describe outcomes through that actor when the author does. "He can't do it" and "one happy alien" maintain narrative continuity that a detached state description loses.
9. **Close interactive loops.** After a code milestone changes visible behavior, tell the reader to try it and name what they should observe. A tutorial should not move from implementation straight to summary when the reader can immediately test the result.
10. **Keep the author's order around a picture.** Notice what they put before the picture (the state, the cause, or the comparison) and what they put after it (the consequence), and do the same everywhere else. [figures.md](figures.md) has the rest of the rules.
11. **Tell an empty bridge from a warm one.** "JavaScript will handle that next" adds nothing when the next heading is "Add the JavaScript." Two sentences that say what we just did and why we now need the code are worth keeping, and they are never a run-on or a needless recap.
12. **Preserve purposeful emphasis and humor.** Strong emphasis around a gating phrase such as "only if," a mild complaint in parentheses, or one well-placed emoji can carry tone and memory. Do not normalize those details into neutral prose unless they obscure the meaning.
13. **Follow the author's way of ending.** If they close with a plain summary followed by the deeper mechanics, keep both. Don't turn one ending into a template for everything.
14. **Propagate the learned pattern across the whole draft.** After identifying a preference, scan untouched sections for the same opportunity. Do not apply the author's voice only to the paragraphs they happened to edit.
15. **Run a holdout check.** Pick two sections the author did not revise and ask whether the inferred rules improve them without inventing a new voice. If the rewrite sounds more like a caricature, narrow the rule.

We aren't trying to copy every little habit. We want to learn which choices control the pacing, the warmth, the clarity, and how the author talks to the reader.

## Flag Before You Rewrite

Do this once the author has asked for new prose, or when an editorial conversation is over.

Give a compressed critique first, then the revision. Use the categories in [critique.md](critique.md), but report only the decisions that matter to the rewrite rather than every local correction. Someone who sees the new draft first reads the flags as justification for edits already made rather than as decisions they still get to make.

Flag each of these that applies:

- **Grammar and mechanics that affect the revision.** Name agreement, tense, modifier, reference, sentence-boundary, or punctuation problems precisely. Routine local corrections can stay implicit in the revised prose.
- **Claims that need checking.** Anything stated as fact that you cannot verify: version numbers, benchmarks, dates, attributions, and any "X is faster than Y." Say what specifically you could not confirm rather than labeling the whole paragraph as unverified.
- **Confusing, abrupt, or badly ordered sections.** Where a reader following along would lose the thread, where two paragraphs are welded together with the step between them missing, and where something is explained before the thing it depends on.
- **Voice or tone shifts that would change the author.** Flag an accidental marketing voice, generic warmth, or a change in register before you edit it. Leave deliberate informality, spoken hedges, repeated nouns, and playful exaggeration alone.
- **Wording that sounds generated.** Use [voice.md](voice.md) to name what is wrong. Quote the line so the author can see it, and rewrite it as plain, spoken, complete sentences.
- **Missing context.** The author often knows something so well that they forgot to say it, such as the setup, the constraint, or why the obvious approach fails. Also look for a term that is never explained, and for a topic whose name shows up before anyone describes it.
- **Places where a diagram or example would help.** Name the paragraph and say what the visual would show, not just that one would be nice.

Quote the line, say what is wrong in a sentence, and move on. A flag pass longer than the draft it reviews is its own failure.

Then explain the changes that mattered, in a few lines, and hand over the revised draft. Leave out the changes that did not matter, because a full changelog of comma edits buries the two decisions they actually need to look at.

## Where This Does Not Apply

**Short-form cleanup returns the text first.** See The Cleanup Job in [short-form.md](short-form.md). No one wants a five-bullet review of their two-sentence Slack message. If something in it is genuinely wrong, say so in one line after the cleaned version.

**Writing from scratch has no draft to diagnose,** so there is no flag pass. The standards still hold. If you find yourself reaching for a number, a source, or an example you do not actually have, do not invent one to make the piece feel finished. Name it as something the author needs to supply, and keep writing around the gap.

**If the user asks for the revised draft only,** give them the draft only. Fold anything you would have flagged into one short paragraph after it, or drop it if it is minor. Their prompt beats this section every time.

## Before You Send a Revision

- The flags come first, and each one quotes the line it is about.
- No claim, number, story, or confidence was added that the author didn't bring.
- The argument is still the author's argument. You raised any disagreement instead of editing it in.
- When the author gave you their own words, those sentences are still the spine of the piece, and you named the paragraphs that contain none of them.
- Hedges that carry legal, medical, financial, safety, or real technical uncertainty are still there.
- You read the paragraphs you changed next to the ones you didn't, and they sound like the same person.
