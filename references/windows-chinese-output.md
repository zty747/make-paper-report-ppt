# Windows Chinese Output

Use this guide when generating Chinese-heavy PPTs, Markdown scripts, or Python code on Windows.

## Problem

PowerShell pipelines can corrupt Chinese text when command text is passed through an encoding path that is not UTF-8. A common failure mode is Chinese becoming question marks in generated `.pptx` or `.md` files.

## Safe Patterns

Prefer one of these:

- Edit files with `apply_patch`; it preserves Unicode content.
- Put Chinese-heavy Python generation code in a `.py` file with `# -*- coding: utf-8 -*-`, then run `python file.py`.
- Write Markdown with Python using `Path.write_text(text, encoding="utf-8")`.
- In PowerShell, use explicit UTF-8 when writing text: `Set-Content -Encoding utf8`.

## Avoid

- Avoid passing large Chinese Python programs through PowerShell here-strings and pipes such as `@' ... '@ | python -` when the output file will contain Chinese.
- Avoid relying on console display to judge whether Unicode content is correct. The console may show mojibake even when the file is correct, or hide corruption until later.

## Verification

After generating Chinese files, verify with Python:

```python
from pathlib import Path
s = Path("output.md").read_text(encoding="utf-8")
print(s[:100].encode("unicode_escape").decode())
```

For PPT files, use `python-pptx` to read slide text and print `unicode_escape`. If the result contains `\u4e00`-style escapes for Chinese characters, the file preserved Unicode. If it contains literal question marks replacing Chinese text, regenerate through a safe pattern.

