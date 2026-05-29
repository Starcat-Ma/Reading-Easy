# Packaging Notes

## Packages

- `dist/reading-easy-codex-plugin.zip`: Codex plugin package.
- `dist/reading-easy-claude-skill.zip`: Claude Code skill package.

## Codex Package Contents

The Codex package contains:

- `.codex-plugin/plugin.json`
- `skills/reading-easy/SKILL.md`
- `skills/reading-easy/references/`
- `assets/promo/`
- `README.md`
- `docs/`

## Claude Code Package Contents

The Claude Code package contains only the callable skill directory:

- `reading-easy/SKILL.md`
- `reading-easy/references/`
- `reading-easy/agents/openai.yaml`

## Naming

- Internal id: `reading-easy`
- Public brand: `reading_easy`

## Core Module Names

The public module names are:

- `paper-reading-decision`
- `research-topic-mapper`
- `paper-digest-generator`
- `weekly-research-reporter`
- `zotero-obsidian-note-maker`

The module names were renamed from earlier draft names to make the project more descriptive, publication-ready, and clearly distinguishable from related academic skill projects.

## Output Contract

`reading_easy` is file-first by default. Core workflows write full deliverables to `.md` files under `reading_easy_outputs/`, while chat replies only include the generated file path, purpose, 3-5 summary bullets, and next action.
