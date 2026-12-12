# Likeness Evals

These scripts measure how closely a KONVO-generated article matches Kirupa's own long-form writing on kirupa.com. They produce a single likeness score per run along with six per-dimension scores. Kirupa's own average article scores 100%.

## What Gets Measured

Each article becomes a stream of blocks: headings, paragraphs, images, code, lists, tables, and notes. HTML pages from kirupaWWW and Markdown drafts with `[Diagram: ...]` markers go through the same pipeline, so the two are directly comparable. From that stream, `konvo_style.py` computes 39 features in five groups, and `score.py` adds a function-word fingerprint as a sixth group:

| Group | Examples |
| --- | --- |
| Tone and voice | we, you, and I per 1k words, contractions, questions, exclamations, parentheses, ellipses, spoken hinges, AI vocabulary and constructions, bold |
| Sentence length | median, IQR, percent of sentences of 5 words or fewer, percent of 30 words or more |
| Paragraph spacing | sentences per paragraph, single-sentence paragraphs, colon handoffs, Title Case headings |
| Visual pacing | images and code blocks per 1k words, prose words between visual breaks, lists, headings |
| Length | prose words, intro words |
| Word choice | Burrows' Delta over Kirupa's 120 most frequent function words |

For each group, an article's robust z-distance from Kirupa's median is ranked against the distances of Kirupa's own articles. An article as typical as his median article scores 100. An article that is more atypical than 90 percent of his articles scores 20. Overall likeness is the mean of the six groups, divided by the mean score of Kirupa's own articles.

## References

- `dsa` (primary): 23 book-era data structures and algorithms tutorials. This is the writing that became Kirupa's algorithms book, and it is the best match for how he writes now.
- `all`: 436 Kirupa-authored tutorials. This includes every pre-AI article of 300+ words that appears in the 2014 to 2020 sitemaps, plus the DSA set.

Prose always comes from the first commit of kirupaWWW, which is the pre-Nightowl backup. Bylines come from the current checkout, because they were added in a later migration. Guest authors are excluded, and the appended "AI assistant or robotic overlord" line is stripped.

## Running It

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
export KIRUPAWWW=/path/to/kirupaWWW
mkdir -p www_init
git -C $KIRUPAWWW archive $(git -C $KIRUPAWWW rev-list --max-parents=0 HEAD) | tar -x -C www_init
export KIRUPAWWW_SNAPSHOT=$PWD/www_init
.venv/bin/python build_corpus.py          # writes corpus_all.json
# put generated Markdown articles in runs/<name>/*.md
.venv/bin/python evaluate.py <name> dsa   # writes results/<name>.dsa.json and prints feature gaps
.venv/bin/python evaluate.py <name> all
.venv/bin/python fw_diag.py <name>        # function words over- and under-used vs Kirupa
.venv/bin/python plot.py out.png          # likeness per run (runs named run0, run1, ...)
.venv/bin/python evaluate_pages.py <name> dsa ai_fundamentals/foo.htm ...   # score published kirupaWWW pages
.venv/bin/python phrase_rates.py ai_fundamentals/foo.htm ...                # crutch and signature phrase rates
.venv/bin/python test_voice_check.py      # keep scripts/voice_check.py in agreement with konvo_style.py
```

`scripts/voice_check.py` at the top of the repository is the writer-facing version of these measurements: it needs only the standard library and checks one Markdown draft against Kirupa's fingerprint, the measured crutch phrases, and his signature phrases.

The `evaluate.py` table lists every feature with the AI mean, Kirupa's median, and a z-score. Features flagged `<<` are the ones worth turning into a skill revision.

## The Tuning Log

`results/` holds the scores from the tuning pass that produced the "Kirupa's Long-Form Fingerprint (Measured)" section of `SKILL.md`. `TUNING_REPORT.md` describes each revision and the situations where Kirupa's writing read as more human than the generated drafts.
