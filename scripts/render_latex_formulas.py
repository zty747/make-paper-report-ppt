#!/usr/bin/env python3
"""Render LaTeX-style math formulas to transparent PNG files.

Input JSON format:
[
  {"name": "eq_hpa", "latex": "\\mathbf{F}_{\\mathrm{mlp}} = ...", "fontsize": 24},
  ...
]
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib.pyplot as plt


def render_formula(latex: str, output: Path, fontsize: float = 24, dpi: int = 240) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    fig = plt.figure(figsize=(0.01, 0.01), dpi=dpi)
    fig.patch.set_alpha(0)
    text = fig.text(0, 0, f"${latex}$", fontsize=fontsize, color="#1E1E1E")
    fig.canvas.draw()
    bbox = text.get_window_extent(fig.canvas.get_renderer()).expanded(1.08, 1.25)
    width, height = bbox.width / dpi, bbox.height / dpi
    plt.close(fig)

    fig = plt.figure(figsize=(width, height), dpi=dpi)
    fig.patch.set_alpha(0)
    fig.text(0.02, 0.5, f"${latex}$", fontsize=fontsize, color="#1E1E1E", va="center")
    fig.savefig(output, transparent=True, bbox_inches="tight", pad_inches=0.04)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("json_file", type=Path)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--dpi", type=int, default=240)
    args = parser.parse_args()

    specs = json.loads(args.json_file.read_text(encoding="utf-8"))
    for spec in specs:
        name = spec["name"]
        latex = spec["latex"]
        fontsize = spec.get("fontsize", 24)
        output = args.output_dir / f"{name}.png"
        render_formula(latex, output, fontsize=fontsize, dpi=args.dpi)
        print(output)


if __name__ == "__main__":
    main()
