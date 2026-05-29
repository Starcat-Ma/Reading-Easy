# Agent Calling Guide

## Default Calling Pattern

When using `reading_easy`, ask the agent to write a Markdown file by default:

```text
Use reading_easy to analyze the following paper abstract.
Create the full output as a Markdown file.
In chat, return only the file path, purpose, 3-5 summary bullets, and next step.
```

## Required Output Contract

All module calls should include or imply:

```text
output_mode: file-first
output_root: reading_easy_outputs/
chat_response: path + purpose + 3-5 bullets + next action
```

## Module Examples

### Paper Note

```text
用 reading_easy 生成 paper-reading-decision。
默认写入 reading_easy_outputs/paper_notes/。
聊天里只返回文件路径和简短摘要。
```

### Survey

```text
用 reading_easy 为这个主题生成 research-topic-mapper 输出。
默认写入 reading_easy_outputs/topic_surveys/。
不要在聊天框粘贴全文。
```

### Weekly Report

```text
用 reading_easy 整理本周科研进展。
默认写入 reading_easy_outputs/weekly_progress/。
聊天只返回文件路径、摘要和下周建议。
```

## Inline Override

If the user explicitly says “直接在聊天里输出全文”, obey that request and do not write a file unless they also ask for one.
