# AGENTS.md

Guidance for AI coding agents (Claude Code, Codex, Warp, etc.) working in this repository.

## What this repo is

A portable agent skill implemented entirely as Markdown. The runtime artifact is `SKILL.md`: the agent reads its YAML frontmatter and editor prompt. There is no build step, and the repo should avoid wording that limits support to one or two harnesses.

This is the Ukrainian-language counterpart to [blader/humanizer](https://github.com/blader/humanizer). It is **not a translation**. The universal structural layer is adapted from that skill; the Ukrainian-specific layer is the reason this repo exists and carries most of the value.

## Key files

- `SKILL.md` — the skill itself. Portable YAML frontmatter (`name`, `description`, `license`, `metadata.version`) followed by the numbered pattern list with було/стало examples. **Source of truth.**
- `README.md` — for humans: installation, usage, both pattern tables, version history. Written in English so the repo is legible to people evaluating it from outside the Ukrainian-speaking world; pattern names stay in Ukrainian to match `SKILL.md`. The README is a shop window for the skill, so keep it free of the patterns the skill removes.
- `references/slovnyk-zamin.md` — optional extended replacement dictionary. The skill must stay usable without it.
- `references/doslidzhennia.md` — the research the Ukrainian layer is built on. Background, not runtime instructions.
- `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json` — Claude Code plugin manifests.
- `scripts/validate-package.py` — dependency-free checks used locally and in CI.

## The maintenance contract

`SKILL.md` and `README.md` must stay in sync.

- **Patterns:** the skill defines **37 numbered patterns**, `## N.` headings, split into Частина I (1–18, Ukrainian-specific) and Частина II (19–37, universal). If you add, remove, or renumber any, update both README tables, the `PATTERN_COUNT` constant in the validator, and every cross-reference in the same change.
- **Layer boundary:** keep the Ukrainian-specific patterns first. That ordering is deliberate — it is what the skill is for, and the model should scan for суржик and кальки before it starts trimming rule-of-three.
- **Version:** `SKILL.md` frontmatter stores the version under `metadata.version`, `README.md` has a "Version history" section, and `.claude-plugin/plugin.json` has a `version` field. Bump them together. Keep the skill version under `metadata`; a top-level `version` key is not portable across Agent Skills hosts. (`marketplace.json` intentionally omits a version so `plugin.json` stays the package source of truth.)
- **Compatibility:** keep install and usage language harness-neutral. Claude Code, OpenCode, and Codex are examples, not limits.
- **Validation:** run `python3 scripts/validate-package.py`, `npx skills add . --list`, and `claude plugin validate .` before publishing.
- **Non-obvious fixes:** if you change the prompt to handle a tricky failure mode, add a short note to the README version history explaining what was fixed and why.

## Editing SKILL.md

- Preserve valid YAML frontmatter (formatting and indentation).
- The prompt below the frontmatter is the product. Edit it like a careful instruction document, not code.
- Write the body in Ukrainian. The `description` field stays bilingual so the skill triggers on both Ukrainian and English requests.
- **Dogfood §14.** The validator rejects invisible Unicode characters and Latin/Cyrillic homoglyph mixing anywhere in `SKILL.md`, `README.md`, and `references/slovnyk-zamin.md` (outside fenced code blocks). A skill that tells people to strip zero-width spaces cannot ship with them.
- **Do not port the English em dash ban.** In Ukrainian, тире between subject and predicate is mandatory grammar and тире in ranges (2020–2024) is standard typography. §13 and the "Що не чіпати" section encode that distinction; keep them consistent if you touch either.
- Keep the "Що не чіпати" section honest. Over-correction is the main failure mode for this skill: forms on -но/-то, галицький варіант, and deliberate суржик in dialogue are all legitimate Ukrainian that a careless pass will destroy.

## Attribution

The universal layer and the package layout derive from blader/humanizer (MIT). `LICENSE` carries both copyright notices, as MIT requires. Keep the upstream notice in place.
