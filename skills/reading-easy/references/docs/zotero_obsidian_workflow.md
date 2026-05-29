# Zotero + Obsidian Workflow

## Recommended Structure

```text
Zotero
  collections/
  citekeys/
  PDFs/

Obsidian
  Literature/
  Topics/
  Weekly/
  Surveys/
  Index/
```

## Zotero Metadata

建议保留：

- citekey
- title
- authors
- year
- DOI
- URL
- abstract
- tags
- collection
- PDF path
- notes path
- related papers

支持输入：

- BibTeX
- Better BibTeX citekey
- RIS
- CSV
- Zotero RDF
- manually copied metadata

## Obsidian Note Types

- `paper-note`
- `topic-note`
- `survey-note`
- `weekly-literature-report`
- `weekly-progress-report`
- `digest-note`

## Linking Convention

- Paper note file name: `@citekey - Short Title.md`
- Topic note: `Topic - <topic name>.md`
- Weekly note: `Weekly - YYYY-WW.md`
- Use backlinks: `[[Topic - ...]]`, `[[Weekly - ...]]`, `[[Survey - ...]]`

## Reading Status

Recommended values:

- `unread`
- `skimmed`
- `deep-read`
- `cited`
- `archived`
