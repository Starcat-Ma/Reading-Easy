# File-first Output Contract

`reading_easy` 的核心工作流默认生成 Markdown 文件，而不是在聊天框里输出长文。

## Default Behavior

1. Create a `.md` file for the requested workflow.
2. Put the complete deliverable in that file.
3. Reply in chat with only:
   - generated file path
   - file purpose
   - 3-5 bullet summary
   - recommended next action

## Inline Output Exception

Only paste the full Markdown in chat when the user explicitly asks for:

- “直接在聊天里输出”
- “不要写文件”
- “inline output”
- “paste the full markdown here”

## Fallback When Files Cannot Be Written

If the runtime cannot write files:

1. Say that file writing is unavailable.
2. Provide a suggested filename.
3. Provide the complete Markdown content in one fenced block.

## Default Output Root

Use this root unless the user provides an Obsidian vault path or another output path:

```text
reading_easy_outputs/
  research_digests/
  paper_notes/
  topic_surveys/
  weekly_literature/
  weekly_progress/
  zotero_obsidian_notes/
  codex_prompts/
  academic_writing/
```

## Directory Mapping

| Workflow | Directory |
|---|---|
| `paper-digest-generator` | `reading_easy_outputs/research_digests/` |
| `paper-reading-decision` | `reading_easy_outputs/paper_notes/` |
| `research-topic-mapper` | `reading_easy_outputs/topic_surveys/` |
| `weekly-research-reporter` literature report | `reading_easy_outputs/weekly_literature/` |
| `weekly-research-reporter` progress report | `reading_easy_outputs/weekly_progress/` |
| `zotero-obsidian-note-maker` | `reading_easy_outputs/zotero_obsidian_notes/` |
| reusable Codex prompt | `reading_easy_outputs/codex_prompts/` |
| academic writing or polish note | `reading_easy_outputs/academic_writing/` |

## Filename Pattern

```text
YYYY-MM-DD__short-topic__workflow.md
```

Examples:

- `reading_easy_outputs/paper_notes/2026-05-29__scientific-claim-verification__paper-note.md`
- `reading_easy_outputs/topic_surveys/2026-05-29__wearable-sleep-screening__topic-survey.md`
- `reading_easy_outputs/weekly_progress/2026-05-29__evidence-aware-assistant__weekly-progress.md`

## Final Chat Response Template

```markdown
已生成文件：`path/to/file.md`

用途：一句话说明这个文件用于什么。

摘要：
- ...
- ...
- ...

下一步建议：...
```
