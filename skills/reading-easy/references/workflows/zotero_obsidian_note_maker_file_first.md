# Workflow: Zotero-Obsidian Note Maker

## Output

Write the note to:

```text
reading_easy_outputs/zotero_obsidian_notes/YYYY-MM-DD__citekey-or-short-title__obsidian-note.md
```

## Steps

1. Extract Zotero metadata and available note content.
2. Load `references/modules/zotero-obsidian-note-maker.md`.
3. Load `references/templates/obsidian-paper-note-template.md`.
4. Preserve citekey, DOI, URL, PDF path, note path, tags, related notes, and missing fields.
5. Reply in chat with path, purpose, 3-5 bullets, and next action.
