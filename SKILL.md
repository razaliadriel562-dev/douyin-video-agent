---
name: douyin-video-agent
description: Create practical no-face Douyin/TikTok-style short video packages for AI tools, coding agents, automation workflows, open-source projects, and GitHub releases. Use when Codex needs to turn an idea, repo, tool, feature, or workflow into a publish-ready package with script, shot list, captions, cover text, title options, description, and optional rough video assets.
---

# Douyin Video Agent

## Overview

Produce a short-video package for AI-tool/tutorial accounts. Optimize for no-face recording, practical value, fast hooks, screen-recording scenes, and publishable metadata.

Default output goes into a topic folder containing:

```text
script.md
shotlist.md
captions.srt
post.md
assets_checklist.md
```

## Workflow

1. Identify the content type:
   - **tool-discovery**: new tool, open-source repo, GitHub project.
   - **workflow-demo**: automation flow, coding agent usage, AI productivity process.
   - **skill-release**: a Codex skill or GitHub release to announce.
   - **comparison**: compare tools on one concrete task.

2. Pick one hook pattern from `references/patterns.md`.

3. Keep one video to one promise:
   - “让 AI 一秒读懂 X”
   - “帮你快速完成 X”
   - “你只用了 X% 能力？N 个必装 Y”
   - “我做了个 X，自动帮你完成 Y”

4. Generate a no-face package:
   - Script: 45-75 seconds, spoken Mandarin, no abstract lecture.
   - Shot list: screen-only scenes, each with what to record.
   - Captions: short lines, 1-2 lines per subtitle block.
   - Post copy: title, description, hashtags, cover text.
   - Asset checklist: exact files/screens the user should record.

5. If a local folder is available, run:

```bash
python scripts/make_package.py --topic "..." --out ./out
```

Use the script for deterministic package scaffolding, then improve the script manually for the specific topic.

## Style Rules

- Do not make a generic “AI is powerful” video.
- Start with a concrete pain, mistake, or result in the first 3 seconds.
- Show a result before explaining mechanism.
- Prefer real screen actions over talking-head narration.
- Avoid fake precision and exaggerated claims.
- Preserve caveats: who should use it, where it fails, what it does not solve.
- End with one concrete next action, not a vague summary.

## References

- Read `references/patterns.md` when choosing titles, hooks, and structure.
- Read `references/no-face-production.md` when producing shot lists and asset instructions.
- Read `references/github-release-video.md` for videos that announce a GitHub repo or Codex skill.
