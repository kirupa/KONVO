# Figures

Use this file when you draw, brief, or check a picture. In these articles the pictures do
most of the explaining, so a picture that repeats the text or decorates it doesn't belong.
[SKILL.md](../SKILL.md) covers how to plan the pictures. This file covers the pictures
themselves.

## Visual Teaching Rules

### Mark Where Pictures Go

When you are writing and someone else is drawing, put a marker where the picture belongs.
Don't collect them at the end.

- `[Diagram: what it shows]` is for anything that teaches.
- `[Levity: what it shows]` is for a picture that is only there for a laugh.

Keep each marker to two to four short sentences, and make it exact enough that a designer or an
image model could draw it without asking a question. End it with `Alt:` and one line that
says what the picture tells the reader. For a joke, the alt text tells the joke.

- Good: `[Diagram: the same 4-node graph as before. Node C is now green, and its distance
  label changed from infinity to 7. Edge B-C is highlighted because it produced the update.
  Nothing else changed. Alt: node C gets a distance of 7 through node B.]`
- Too vague: `[Diagram: a picture of the algorithm working]`

If you were asked to make the pictures, write the marker anyway so the plan survives when
a picture gets replaced. If you can't make them, say so and leave the markers in.

### Keep the Scene the Same

Use the same objects, layout, colors, and labels from one picture to the next, and change
one thing. The reader sees the change right away because nothing else moved. That one
change can be a value, a highlighted path, a crossed-out item, or a pointer.

Kirupa's tutorials have about ten pictures for every 1,000 words, and something other than
text (a picture, code, or a table) about every 65 words. In a walkthrough, nearly every
step gets its own picture. If two or three paragraphs go by, something changed, and there is no
picture, add one. An article that is mostly about code can get by with fewer.

Show the idea first, and then the code for it.

### Pick the Right Kind of Picture

- Simple, labeled, high-contrast drawings with one thing to look at
- Two versions side by side when the reader has to compare them
- A second drawing of the same data in another form, such as an array and then its tree
- A chart for measurements, and a table for exact values
- A real screenshot when the piece is about a real product or page

Skip stock photos, crowded scenes, and anything that is there to fill space. Don't draw a
made-up scene to stand in for an idea that a plain sentence covers.

### Introduce Every Picture

The sentence before a picture says what we are about to see, and it usually ends in a
colon:

- "Here is the weighted graph we will use:"
- "This is what our tree looks like once we add the third file:"

That sentence does the job of a caption, so don't write captions. Don't draw a title or a
caption inside the picture either, not even a small gray line across the top. Legends, axis
labels, and data labels stay. After the picture, pick up from what it showed. Never write
"as you can see in the figure above."

### After a Figure, Say It Simply

The paragraph after a figure tells the reader what the figure can't show, which is usually
why something happened. Use words a 12-year-old could follow. Watch for four habits:

- **A verdict about the picture.** "Both ends are occupied." "The pattern is clear." Point
  at something instead ("Look at the two ends of the dial."), or start with someone doing
  something.
- **A new name for something the picture already labeled.** If the figure says "filing
  issues," the text says "filing issues" too.
- **No one in charge.** Things in a picture don't run or sit there by themselves. Make us or
  the character the subject of the sentence.
- **Reasons packed into one clause.** Give one reason per sentence, in the order you would
  say them out loud.

This paragraph followed a dial with four settings for how much a bakery's developer, Jules,
lets AI agents do alone:

> Both ends are occupied. The checks before every deploy and the intake that files issues
> run with nobody watching, because their mistakes are cheap, easy to undo, and they run
> constantly. Menu copy, photos, and prices sit at the other end, because a wrong price or
> a bad photo is a decision about the business, not a bug.

Here is the plain version:

> Look at the two ends of the dial. On the fully automated end, Jules lets the checks and
> the issue filing run on their own. They run all the time, and when they get something
> wrong, it's cheap and easy to undo. On the other end, Jules writes the menu copy, picks
> the photos, and sets the prices. Those are decisions about the bakery, and Jules wants to
> make them personally.

### Words Inside a Picture

Every label, box, and callout is a plain phrase or sentence that someone would say out
loud. A small box makes a slogan tempting, so check each one:

- Before: "Changes that look right and are wrong." "A green check we can't trust."
- After: "The fix passes review and breaks something the agent never saw." "We can't tell
  whether the bug is really fixed."

Don't put the name of the topic in a picture that comes before the text has described it.

### Arrows and Callouts

Arrows in generated pictures go wrong often, so look closely at every one of them in the
rendered picture before you show it to anyone.

- **Aim.** The head stops just short of its target and points at the target's center. It
  never lands inside it.
- **Gap.** Leave 10 to 16px of white space between the arrow's ink and the target's visible
  edge. Measure from the closest ink, including both barbs of the head and the stroke. On a
  slide, leave at least 0.08in (about 6pt). An icon's transparent padding doesn't count as
  part of the icon, so don't stop far away because of it.
- **Shape.** An arrow can be straight or curved, and that includes the arrow from a callout.
  Pick whichever one gets to the target more clearly. A callout's arrow is one straight line
  or one smooth curve. An arrow between two boxes can also turn a corner with a rounded
  elbow. In every case, the last stretch lines up with the head. Avoid S-curves in small
  gaps, tight hooks, kinks, and sudden turns just before the head.
- **Clearance.** Arrows stay off labels and icons.
- **Over pictures.** When an arrow crosses a photo, a picture frame, or colored art, put a
  white outline under it (the same line and head in white, about 13px wide under a 4px
  arrow). The head lands on a calm patch, never on the frame, its edge, or busy detail.
  Keep the caption about 50px away from a frame, and let a longer arrow cover the distance.
- **Main body.** Point at the main part of the thing, away from small parts beside it, such
  as a lamp's bowl instead of its flame. If a curve would crowd one, use a straight arrow.
- **Where callouts go.** Put a callout in the open space beside its target. In a chart, that
  is usually to the right of the data. Never put one between row labels, axis labels, or
  legend entries, because it reads as one more label. If the space is tight, wrap the
  callout onto two short lines, trim an empty part of the axis, or widen the picture.
- **Even rows.** Don't stretch the gap between two rows to fit a callout. Uneven rows look
  like groups that the data doesn't have.

### Joke Pictures

A joke picture gives the reader a break. Deleting it should cost them nothing but the
laugh. There are two good spots for one. The first is near the start, where you admit that
the topic is strange. The second is the first moment the mechanism does something we
didn't expect, such as an answer that comes back "yes-ish." Put the joke on the confusion, before
you clear it up.

Use one to three in a piece of any length. (A small joke inside a teaching picture doesn't
count.) Never put one inside a set of steps, because the
reader is keeping track of values there. Introduce it with a sentence, the same as any other
picture.

## Check the Picture Against the Text and Code

Open every finished picture and read it. Never guess what is in one from its file name.

- Every value, count, position, label, and color in the text matches the picture.
- Every value in the text also appears in the code it points at. A function described as
  returning `false` really does return `false`.
- When the text shows a shortened list, every item we talk about is in the part we show.
- The names of people, products, and companies are spelled correctly.

## Credit Other People's Pictures

If a picture isn't ours, link to where it came from in the sentence that introduces it:

- "...in any moving scene ([image source](https://example.com/article)):"

If you can't find the source, say so when you hand over the draft.

## Notes and Asides

Write a note as a blockquote that starts with a bold label:

```
> **Note: What is Collision Detection?**
> The textbook definition is...
```

Don't put a heading inside the blockquote. It breaks when the page is converted.
