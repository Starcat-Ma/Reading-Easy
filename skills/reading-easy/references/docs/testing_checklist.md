# Testing Checklist

Use this checklist when validating `reading_easy`.

## File-first Behavior

- [ ] Single-paper task creates a `.md` file under `reading_easy_outputs/paper_notes/`.
- [ ] Survey task creates a `.md` file under `reading_easy_outputs/topic_surveys/`.
- [ ] Digest task creates a `.md` file under `reading_easy_outputs/research_digests/`.
- [ ] Weekly literature task creates a `.md` file under `reading_easy_outputs/weekly_literature/`.
- [ ] Weekly progress task creates a `.md` file under `reading_easy_outputs/weekly_progress/`.
- [ ] Zotero/Obsidian task creates a `.md` file under `reading_easy_outputs/zotero_obsidian_notes/`.

## Chat Response

- [ ] Final chat response includes generated file path.
- [ ] Final chat response includes file purpose.
- [ ] Final chat response includes 3-5 summary bullets.
- [ ] Final chat response includes recommended next action.
- [ ] Final chat response does not paste the full Markdown unless the user explicitly requested inline output.

## Evidence Rules

- [ ] Abstract-only inputs are labeled as abstract-only.
- [ ] Missing full-text information is marked as missing.
- [ ] No citations, datasets, methods, experiments, or results are invented.

## Packaging

- [ ] Codex zip includes `.codex-plugin/plugin.json`.
- [ ] Claude zip does not include `.codex-plugin/plugin.json`.
- [ ] Both packages include updated `SKILL.md` and references.
