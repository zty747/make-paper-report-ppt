#!/usr/bin/env python3
"""Create a Markdown scaffold for writing per-slide speaker scripts."""

from __future__ import annotations

import argparse
from pathlib import Path

from pptx import Presentation


def slide_texts(slide) -> list[str]:
    parts: list[str] = []
    for shape in sorted(slide.shapes, key=lambda s: (s.top, s.left)):
        if not getattr(shape, "has_text_frame", False) or not shape.has_text_frame:
            continue
        text = " / ".join(line.strip() for line in shape.text.splitlines() if line.strip())
        if text:
            parts.append(text)
    return parts


def title_for(parts: list[str], index: int) -> str:
    if not parts:
        return f"第 {index} 页"
    title = parts[0].strip()
    return title[:60] + "..." if len(title) > 60 else title


def build_scaffold(pptx: Path) -> str:
    prs = Presentation(str(pptx))
    lines: list[str] = ["# 逐页演讲稿", ""]
    for index, slide in enumerate(prs.slides, start=1):
        parts = slide_texts(slide)
        lines.append(f"## 第 {index} 页：{title_for(parts, index)}")
        lines.append("")
        if parts:
            lines.append("页面内容提示：")
            for part in parts[:6]:
                lines.append(f"- {part}")
            lines.append("")
        lines.append("演讲稿：")
        lines.append("")
        lines.append("[在这里写这一页的口语化讲解。]")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("pptx", type=Path)
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()

    output = args.output or args.pptx.with_name(f"{args.pptx.stem}-speaker-script.md")
    output.write_text(build_scaffold(args.pptx), encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()
