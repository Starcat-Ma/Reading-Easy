# Workflow Overview

```mermaid
flowchart TD
  A["Paper Source / API / Manual Input"] --> B["Paper Digest Generator"]
  B --> C["Paper Reading Decision"]
  C --> D["Research Topic Mapper"]
  D --> E["Weekly Research Reporter"]
  E --> F["Obsidian Knowledge Base"]
  F --> G["Zotero Citation / Metadata Management"]
  G --> C
```

## Workflow 1: Daily Or Weekly Paper Discovery

1. Collect paper entries from a source.
2. Convert entries into the common metadata schema.
3. Use `paper-digest-generator` to create a Chinese digest.
4. Select high-priority papers for `paper-reading-decision`.

## Workflow 2: From Paper Notes To Survey

1. Generate one note per important paper.
2. Extract research problem, data, method, result, limitation.
3. Feed notes into `research-topic-mapper`.
4. Produce branch questions, method landscape, open questions, and research gaps.

## Workflow 3: Weekly Research Reflection

1. Collect papers read, progress notes, outputs, blockers, and plans.
2. Generate literature reading report and progress report.
3. Add unresolved questions to supervisor/collaborator discussion list.
4. Link the weekly report to paper notes and topic notes in Obsidian.
