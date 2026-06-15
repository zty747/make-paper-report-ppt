#!/usr/bin/env python3
"""Inspect a PowerPoint deck's slide structure for SR-style paper reports."""

from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE


EMU_PER_INCH = 914400


def inches(value: int) -> float:
    return round(value / EMU_PER_INCH, 2)


def shape_kind(shape) -> str:
    if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
        return "picture"
    if getattr(shape, "has_text_frame", False) and shape.has_text_frame:
        return "text"
    return str(shape.shape_type).split("(")[0].strip().lower()


def collect_run_stats(slide):
    fonts: Counter[str] = Counter()
    sizes: Counter[float] = Counter()
    for shape in slide.shapes:
        if not getattr(shape, "has_text_frame", False) or not shape.has_text_frame:
            continue
        for paragraph in shape.text_frame.paragraphs:
            for run in paragraph.runs:
                if run.font.name:
                    fonts[run.font.name] += 1
                if run.font.size:
                    sizes[round(run.font.size.pt, 1)] += 1
    return fonts, sizes


def compact_text(shape, limit: int) -> str:
    if not getattr(shape, "has_text_frame", False) or not shape.has_text_frame:
        return ""
    text = " / ".join(part.strip() for part in shape.text.splitlines() if part.strip())
    return text[: limit - 3] + "..." if len(text) > limit else text


def inspect(path: Path, text_limit: int) -> None:
    prs = Presentation(str(path))
    print(f"file: {path}")
    print(f"slides: {len(prs.slides)}")
    print(f"size_inches: {inches(prs.slide_width)} x {inches(prs.slide_height)}")

    total_fonts: Counter[str] = Counter()
    total_sizes: Counter[float] = Counter()

    for index, slide in enumerate(prs.slides, start=1):
        fonts, sizes = collect_run_stats(slide)
        total_fonts.update(fonts)
        total_sizes.update(sizes)
        print(f"\nslide {index}:")
        for shape in sorted(slide.shapes, key=lambda s: (s.top, s.left)):
            text = compact_text(shape, text_limit)
            kind = shape_kind(shape)
            if not text and kind not in {"picture", "line"}:
                continue
            print(
                "  "
                f"{kind:<8} "
                f"x={inches(shape.left):>5} y={inches(shape.top):>5} "
                f"w={inches(shape.width):>5} h={inches(shape.height):>5} "
                f"{text}"
            )

    if total_fonts:
        print("\nfonts:")
        for name, count in total_fonts.most_common(10):
            print(f"  {name}: {count}")
    if total_sizes:
        print("\nfont_sizes_pt:")
        for size, count in sorted(total_sizes.items(), reverse=True):
            print(f"  {size}: {count}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("pptx", type=Path)
    parser.add_argument("--text-limit", type=int, default=180)
    args = parser.parse_args()
    inspect(args.pptx, args.text_limit)


if __name__ == "__main__":
    main()
