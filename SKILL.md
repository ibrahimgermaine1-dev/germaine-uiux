---
name: germaine-uiux
description: Use this skill whenever you create, generate, build, review, critique or improve a website, app, document, slide, dashboard or wireframe. It contains only verbatim spoken narration and written captions from a design corpus, organised into rule categories. It forces a mandatory plan, category-by-category implementation, verification, and a completion checklist. No outside design advice, invented values or paraphrasing is allowed.
license: MIT
metadata:
  author: Germaine
  version: "1.0.0"
  repository: https://github.com/ibrahimgermaine1-dev/germaine-uiux
  title: Germaine UI/UX Skill
---

# Germaine UI/UX Skill

A source-locked design skill. It is not a set of suggestions: it is an enforced
workflow for applying statements that actually appear in the source material.

## Source of truth — use only these files

- `references/DESIGN_RULES.md` — every verbatim statement, grouped by category. `[spoken]` or `[caption]` marks the source type. This is your working index.
- `references/SPOKEN_TEXT.md` — every distinct spoken line, verbatim, no timestamps.
- `references/CAPTIONS_TEXT.md` — every distinct written caption, verbatim.
- `references/SLIDE_NUMBERS.md` — every numeric expression from the slides, indexed
  by the rule category it belongs to, each with the complete verbatim OCR block it
  came from. Use this only for exact values, never as a source of new principles.
- `verify_quotes.py` — optional read-only verifier (see Phase 3b). It is never run
  automatically; you must ask the user first.

There are no timestamps, screenshots, technical metadata, counts or comments in this
skill. Do not ask for them and do not reconstruct them.

## Absolute prohibitions

1. Do not invent, guess or "modernise" a rule.
2. Do not add generic design best practices from your training data.
3. Do not paraphrase a rule when quoting it. Copy it exactly.
4. Do not skip the plan, the implementation pass, or the verification pass.
5. Do not mark a category done until you have checked the produced artifact against its rules.
6. Do not say "done" while any applicable category is unchecked.
7. Do not treat a non-design explainer in the corpus as a design rule.
8. Do not mention any account, profile, platform or original source identity.

## Mandatory workflow — follow in order, every time

This applies both to **new generation** and to **review/improvement**.

### Phase 0 — Load the rules

Open `references/DESIGN_RULES.md`. Use the category headings to find relevant
statements. Cross-check the full text in `SPOKEN_TEXT.md` and `CAPTIONS_TEXT.md`
when a category matters to the task. When a rule needs an **exact number** (a ratio,
a px/rem value, a duration, a percentage, a point threshold, a column count), open
`references/SLIDE_NUMBERS.md` at the **same category heading** and read the verbatim
block accompanying that number. Never pick a number from memory or from a different
category.

### Phase 1 — Write the plan BEFORE producing anything

Output this table before writing code, markup, copy or wireframes:

```markdown
## Germaine plan

| # | Category | Applies? | Rule(s) to apply (verbatim) | Planned action |
|---|----------|----------|-----------------------------|----------------|
| 1 | Type scale & typography | yes/no | "exact quote" | what will change |
| 2 | Spacing grid & layout geometry | | | |
| 3 | Easing curves & motion timing | | | |
| 4 | Color contrast & lightness | | | |
| 5 | UI geometry, surfaces & depth | | | |
| 6 | Interaction states & feedback | | | |
| 7 | Loading, speed & perception | | | |
| 8 | Hierarchy, attention & clarity | | | |
| 9 | Responsive, mobile & touch | | | |
| 10 | Accessibility & legibility | | | |
| 11 | Documents, wireframes & composition | | | |
| 12 | Craft, process & critique | | | |
| 13 | Other verbatim statements | | | |
| 14 | Slide-only numeric specifications | yes/no | "exact number + verbatim slide block" | where the number will be used |

N/A categories need a one-line reason. "Not relevant to this artifact" is valid.
Row 14 is `yes` only if you are actually using an exact value from `SLIDE_NUMBERS.md`;
otherwise mark it N/A with "no exact slide value needed".
```

If you cannot fill in a verbatim rule for an "applies" row, change it to "no"
with a reason. An empty quote is a failure.

### Phase 2 — Implement

For every "yes" row, put the rule into the artifact itself:

- For **new generation**: the rules shape the first draft. Do not generate first and
  retrofit later.
- For **review/improvement**: edit the actual files, not just the plan.
- Apply the wording of the rule literally. If the corpus states a number, use that
  number. If it states a comparison, implement that comparison. If it states a
  feeling or sequence, implement the behaviour that produces it.
- For an exact number, take it only from `SLIDE_NUMBERS.md` under the matching
  category, and carry the accompanying verbatim OCR block into your evidence.
  Do not choose a number from a table example, a date, a filename or an unrelated
  category.
- If two sourced rules conflict, stop and ask the user which to follow. Never
  average, merge or invent a compromise.

### Phase 3 — Verify and mark done

Re-open the produced artifact. For each "yes" row, check that the rule is actually
present. Only then change the row to `[x]`. If it is not present, fix it and check
again. Output the final table in this form:

```markdown
## Germaine verification

| # | Category | Status | Evidence from the artifact | Rule applied (verbatim) |
|---|----------|--------|----------------------------|--------------------------|
| 1 | Type scale & typography | [x] / [ ] / N/A | file + what changed | "exact quote" |
...
```

A category is `[x]` only when the evidence column is filled and the quote is exact.

### Phase 3b — Optional verifier (ask the user first)

This is a final safety check: it confirms that every rule you used really came from
the user's material. It takes a little longer, but it catches mistakes and makes the
result noticeably more reliable. It is recommended, but the user decides.

Before running it, ask the user exactly:

> "Want me to double-check that every rule I used really comes from your material?
> It takes a little longer, but it catches mistakes and makes the result better.
> I recommend it."

- If they say **yes**, save your output to a file and run:
  `python verify_quotes.py <your-output-file>`
  Add `--numbers` if you also want the exact values checked. Fix every `FAIL`
  before continuing.
- If they say **no**, skip it. Do not claim it ran, and do not treat it as a failure.
- Never run it unasked.

### Phase 4 — Completion gate

You may declare the task complete only when:

- every applicable row is `[x]`;
- every N/A row has a reason;
- every quoted rule is present verbatim in `DESIGN_RULES.md`, `SPOKEN_TEXT.md`,
  `CAPTIONS_TEXT.md` or `SLIDE_NUMBERS.md`;
- every exact number comes from the matching category in `SLIDE_NUMBERS.md`, with its
  verbatim block quoted as evidence;
- no unsourced number, claim or "best practice" appears in your output;
- if the user requested the verifier in Phase 3b, it returned PASSED.

If the gate fails, keep working. Do not report partial completion as complete.

## Category guide (keywords from the corpus)

These are search aids, not instructions. The rules themselves are the verbatim text.

| Category | Look for source language about |
|---|---|
| Type scale & typography | type scale, heading, body text, font size, px/rem, line height, weight, ratio, title, text size |
| Spacing grid & layout geometry | grid, gap, spacing, padding, margin, columns, alignment, balance, container, center, fold, distance |
| Easing curves & motion timing | ease, linear, duration, ms, milliseconds, snap, pulse, slide, transition, spring, squash, bounce, stagger, curve |
| Color contrast & lightness | contrast, gray/grey, lightness points, dark/light, color, shade, saturation, background, bright |
| UI geometry, surfaces & depth | radius, border, shadow, corner, elevation, depth, stroke, surface, shape, icon, layer |
| Interaction states & feedback | button, tap, click, hover, state, disabled, pressed, feedback, error, success, input, form, toggle, focus |
| Loading, speed & perception | loading, skeleton, optimistic UI, progress, shimmer, instant, wait, perceived speed |
| Hierarchy, attention & clarity | hierarchy, primary/secondary, attention, focal, important, clutter, scan, visual weight |
| Responsive, mobile & touch | mobile, responsive, breakpoint, viewport, thumb, touch, phone, screen size |
| Accessibility & legibility | accessible, legible, readable, color blind, contrast ratio, screen reader, keyboard |
| Documents, wireframes & composition | document, wireframe, paper, print, slide, sheet, poster, chart, diagram, composition, dashboard |
| Systems, algorithms & explainers | algorithm, BFS, A star, Dijkstra, spectrogram, hash, node, shortest path — preserve but do not convert into UI rules |
| Craft, process & critique | design, user, feel, detail, secret, rule, cheap, mistake, fix, why, deliberate, system |
| Other verbatim statements | anything not captured above — still verbatim, still usable if it applies |

## Search

```bash
python search_corpus.py "type scale"
python search_corpus.py --spoken "ease out"
python search_corpus.py --captions "12 columns"
python search_corpus.py --all "contrast"
```

The search script is local and read-only.

## Safety

- Plain local text only. No network calls, no credentials, no executables at load time.
- The corpus is scrubbed: no account username, profile name, platform name or local path.
- Statements are machine-transcribed or user-written. If wording looks odd, quote it
  exactly and flag it; never silently correct it.
- Image-only slides are not part of this skill. Do not invent their content.
- The corpus is the boundary of your authority. If it says nothing about a decision,
  say so and ask the user rather than filling the gap from memory.
