from __future__ import annotations

import argparse
import hashlib
import re
from pathlib import Path


def slugify(text: str) -> str:
    text = re.sub(r"\s+", "-", text.strip().lower())
    text = re.sub(r"[^a-z0-9\u4e00-\u9fff-]+", "", text)
    return text.strip("-")[:48] or "douyin-video"


def package_id(topic: str) -> str:
    return hashlib.sha256(topic.encode("utf-8")).hexdigest()[:12]


def write(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.strip() + "\n", encoding="utf-8")


def build(topic: str, out_root: Path) -> Path:
    pid = package_id(topic)
    folder = out_root / f"{pid}_{slugify(topic)}"
    folder.mkdir(parents=True, exist_ok=True)

    script = f"""
# {topic}

先看结果：这条视频只讲一件事，怎么用 AI 工具把一个具体问题变成可复用工作流。

很多人做 AI 工具教程最大的问题，是先讲工具有多强。但观众真正关心的是：它能不能帮我少做一步、少踩一个坑、少浪费十分钟。

这次的主题是：{topic}。

开头先展示最终结果，然后展示输入是什么、操作怎么做、输出长什么样。中间不要解释太多概念，只保留观众照着做必须知道的步骤。

最后给一个检查清单：谁适合用、什么情况下不要用、下一步怎么复用。
"""

    shotlist = f"""
# Shot List — {topic}

| Time | Screen | Voice |
|---|---|---|
| 0-3s | Final result / generated output | 先看结果 |
| 3-8s | Problem state | 很多人卡在这里 |
| 8-20s | Tool/repo/config | 这次用这个工具 |
| 20-45s | Real operation | 输入、运行、输出 |
| 45-60s | Result + checklist | 谁适合用，哪里会失败 |
| 60-70s | CTA | 下一条发模板/安装/完整流程 |
"""

    captions = f"""
1
00:00:00,000 --> 00:00:03,000
先看结果。

2
00:00:03,000 --> 00:00:08,000
这条只讲一个具体问题。

3
00:00:08,000 --> 00:00:20,000
主题：{topic}

4
00:00:20,000 --> 00:00:45,000
输入是什么，怎么操作，输出长什么样。

5
00:00:45,000 --> 00:01:05,000
最后看适用场景和失败边界。
"""

    post = f"""
# Post Copy

## Titles

1. {topic}
2. 我做了个 AI 工作流，自动完成这件事
3. 别再手动做了，这个流程可以自动化

## Description

这条不是工具新闻，是一个能照着做的 AI 工具实战。

主题：{topic}

下一条发完整模板。

#AI工具 #AI编程 #自动化 #Codex #ClaudeCode #效率工具

## Cover

主标题：AI工具实战
副标题：{topic}
"""

    assets = """
# Assets Checklist

Put optional raw materials here:

```text
assets/screen.mp4
assets/voice.wav
assets/cover.png
```

If no voice is provided, publish as no-face screen video and add Douyin TTS in app.
"""

    write(folder / "script.md", script)
    write(folder / "shotlist.md", shotlist)
    write(folder / "captions.srt", captions)
    write(folder / "post.md", post)
    write(folder / "assets_checklist.md", assets)
    return folder


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--topic", required=True)
    parser.add_argument("--out", default="out")
    args = parser.parse_args()

    folder = build(args.topic, Path(args.out))
    print(folder)


if __name__ == "__main__":
    main()
