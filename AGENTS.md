# Repository instructions for coding agents

This repository is the Agent Skill `germaine-uiux` (human title: **Germaine UI/UX Skill**),
a source-locked design skill.

- When the user asks to create, generate, build, review, critique or improve any website,
  app, document, slide, dashboard or wireframe, read `SKILL.md` in full and follow its
  mandatory plan, category-by-category implementation, verification and completion
  checklist. Do not summarise the rules from this file.
- The rule corpus lives in `references/`. Load the files that `SKILL.md` tells you to load.
  Use only verbatim statements that actually appear in the source. No outside design
  advice, invented values or paraphrasing.
- `search_corpus.py` and `verify_quotes.py` are the quote-verification tools. Use them to
  check that every rule you apply is present verbatim in the corpus.
- For agents without skill support, this file is the entry point; keep the corpus files
  readable.
- License: MIT. See `LICENSE`.
