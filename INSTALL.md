# Install & distribution guide

Canonical form: an [Agent Skills](https://agentskills.io/specification) folder named
`germaine-uiux` containing `SKILL.md`, `references/` and the two Python verification tools.
Agents without skill support use `AGENTS.md`.

> Machine name: `germaine-uiux` — lowercase kebab-case, matches folder name.
> Human title: **Germaine UI/UX Skill**.

| Agent | Project path | Global path | Invoke |
|---|---|---|---|
| OpenCode | `.opencode/skills/germaine-uiux/` | `~/.config/opencode/skills/germaine-uiux/` | `@germaine-uiux` |
| Claude Code | `.claude/skills/germaine-uiux/` | `~/.claude/skills/germaine-uiux/` | `/germaine-uiux` |
| Cursor / Grok Build | `.agents/skills/…` or `.cursor/skills/…` | `~/.agents/skills/…` | `/germaine-uiux` |
| OpenAI Codex | `.agents/skills/…` | `~/.codex/skills/…` | mention the skill name; `AGENTS.md` also works |
| GitHub Copilot | skill folder + `AGENTS.md`; `.github/copilot-instructions.md` included | user instructions | ask in chat |
| Aider / Gemini CLI / Windsurf / Zed / Warp / Devin / Roo / Kilo / Cline | copy `AGENTS.md` or `.cursor/rules/germaine-uiux.mdc` into the project | — | ask in chat |

With the `skills` CLI:

```bash
npx skills add ibrahimgermaine1-dev/germaine-uiux
```

For chat-only use, paste `SKILL.md`, then the corpus file the agent asks for next. The
agent must use only verbatim statements from the corpus and verify quotes with
`search_corpus.py` / `verify_quotes.py`.

Before publishing your fork, replace the repository placeholder in `SKILL.md` metadata
and in these commands with your own GitHub URL.
