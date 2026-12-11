# Germaine UI/UX Skill

A source-locked design skill. It contains **only** verbatim spoken narration and
written post captions from a design corpus, organised into enforceable rule
categories. It forces an AI agent to plan per category, implement the rules in the
actual artifact, verify each category, and mark it done before declaring completion.

## Contents

```
germaine-uiux/
├── SKILL.md              # protocol, mandatory plan/verify tables, completion gate
├── search_corpus.py      # read-only local search
├── verify_quotes.py      # OPTIONAL quote verifier — ask the user before running
├── README.md
└── references/
    ├── DESIGN_RULES.md   # every verbatim statement, grouped by category
    ├── SPOKEN_TEXT.md    # every distinct spoken line, verbatim
    ├── CAPTIONS_TEXT.md  # every distinct written caption, verbatim
    └── SLIDE_NUMBERS.md  # every number from the slides, indexed by rule category
```

No timestamps, screenshots, technical metadata, counts or comments.
`SLIDE_NUMBERS.md` contains numbers only, each with the verbatim slide text it came
from so the agent never has to guess where a value belongs.

## Install

```powershell
Copy-Item -Recurse -Force germaine-uiux "C:\path\to\project\.opencode\skills\germaine-uiux"
```

Then restart OpenCode / reload skills. Invoke by name:

> "Use the Germaine UI/UX Skill to build this landing page."

## The enforcement loop

1. Read `DESIGN_RULES.md`.
2. Write the plan table with all 13 categories before producing anything.
3. Implement every applicable rule in the artifact itself.
4. Verify category by category; mark `[x]` only after checking the output.
5. Pass the completion gate (all applicable `[x]`, every quote verbatim, nothing invented).

## Search

```bash
python search_corpus.py "type scale"
python search_corpus.py --spoken "ease out"
python search_corpus.py --captions "12 columns"
python search_corpus.py --numbers "8px"
python search_corpus.py --all "contrast"
```

## Optional verifier

The verifier double-checks that every rule the agent used really came from the
source material. It takes a little longer, but it catches mistakes and makes the
result better, so the skill recommends it. The agent must ask you first:

> "Want me to double-check that every rule I used really comes from your material?
> It takes a little longer, but it catches mistakes and makes the result better.
> I recommend it."

Only if you agree:

```bash
python verify_quotes.py agent-output.md
python verify_quotes.py agent-output.md --numbers
```

It exits non-zero on any unmatched quote. It is local, read-only and makes no network
calls.

## Safety

Plain local text, no network, no credentials. All account/profile/platform
identifiers removed. Quotes are exact — odd wording is flagged, not silently fixed.
