# douyin-video-agent

A Codex skill for generating no-face Douyin/TikTok-style AI tool tutorial packages.

It turns a topic, GitHub repo, Codex skill, or AI workflow into:

- `script.md`
- `shotlist.md`
- `captions.srt`
- `post.md`
- `assets_checklist.md`

## Example

```bash
python scripts/make_package.py --topic "我做了个 Codex Skill，自动帮我写抖音短视频" --out ./out
```

## Install

Copy this folder into your Codex skills directory:

```bash
~/.codex/skills/douyin-video-agent
```

Then ask Codex:

```text
Use $douyin-video-agent to create a publish-ready no-face Douyin package for my GitHub repo.
```

## Focus

This skill is designed for:

- AI tool tutorials
- coding agent workflows
- automation demos
- GitHub repo launches
- Codex skill announcements

It is intentionally not a generic viral-video generator.
