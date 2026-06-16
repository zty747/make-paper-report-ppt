#!/usr/bin/env python3
"""Check editable subscript/superscript runs in a PowerPoint deck.

This complements inspect_pptx.py: python-pptx's plain text extraction flattens
formatted variables such as F_mlp into Fmlp, so this script inspects the slide
XML directly and reports runs with a non-zero DrawingML baseline.
"""

from __future__ import annotations

import argparse
import sys
import zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path


A_NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}


def iter_slide_names(zf: zipfile.ZipFile) -> list[str]:
    names = [
        name
        for name in zf.namelist()
        if name.startswith("ppt/slides/slide") and name.endswith(".xml")
    ]
    return sorted(names, key=lambda name: int(Path(name).stem.replace("slide", "")))


def collect_baseline_runs(path: Path) -> tuple[Counter[str], dict[str, list[tuple[str, str]]]]:
    counts: Counter[str] = Counter()
    by_slide: dict[str, list[tuple[str, str]]] = defaultdict(list)

    with zipfile.ZipFile(path) as zf:
        for slide_name in iter_slide_names(zf):
            root = ET.fromstring(zf.read(slide_name))
            slide_key = Path(slide_name).stem
            for run in root.findall(".//a:r", A_NS):
                text = "".join(node.text or "" for node in run.findall(".//a:t", A_NS))
                run_props = run.find("a:rPr", A_NS)
                baseline = run_props.get("baseline") if run_props is not None else None
                if not baseline or baseline == "0":
                    continue
                counts[text] += 1
                by_slide[slide_key].append((text, baseline))

    return counts, by_slide


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("pptx", type=Path)
    parser.add_argument(
        "--expect",
        default="",
        help="Comma-separated subscript/superscript run texts expected at least once.",
    )
    args = parser.parse_args()

    counts, by_slide = collect_baseline_runs(args.pptx)
    print(f"file: {args.pptx}")
    print(f"formatted baseline runs: {sum(counts.values())}")

    for slide_name, runs in by_slide.items():
        display = ", ".join(f"{text or '<empty>'}@{baseline}" for text, baseline in runs)
        print(f"{slide_name}: {display}")

    expected = [item.strip() for item in args.expect.split(",") if item.strip()]
    missing = [item for item in expected if counts[item] == 0]
    if missing:
        print("missing expected formatted runs: " + ", ".join(missing), file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
