---
name: make-paper-report-ppt
description: Template-first creation and revision of academic paper presentation PowerPoint decks and per-slide Chinese speaker scripts in the SR style. Use when Codex needs to make, expand, or polish a Chinese paper report PPT from a paper PDF, figures, notes, or an existing deck, especially for research background and contribution framing, overall-to-detail method explanation, formula/tensor-flow callouts, paper-equation crops, experiment interpretation, restrained key-text highlighting, natural page-by-page oral presentation notes, and Windows-safe Chinese output generation.
---

# Make Paper Report PPT

## Overview

Create paper-report PowerPoint decks by copying `assets/SR-template.pptx` first, then adapting its structure, typography, and language. Preserve the SR deck's calm academic style: clear section titles, one main idea per slide, paper figures as evidence, short explanatory paragraphs, sparse red emphasis for genuinely important words, and natural per-slide speaker scripts when requested.

## Core Workflow

1. Copy `assets/SR-template.pptx` to the requested output path. Never edit the asset in place.
2. Read the paper, user notes, and supplied figures. Extract a paper fingerprint: task, problem, motivation, main contributions, method modules, most useful formulas, key experiments, and one-sentence takeaway.
3. Read `references/sr-template-guide.md` before designing slides. Use it for the SR template's page roles, layout patterns, typography, and language style.
4. Read `references/paper-adaptation.md` when choosing page count or adapting the structure to a different kind of paper.
5. Before building method-detail slides, read `references/method-formula-workflow.md` and create a method audit: each module's input/output tensors, formula numbers, shape changes, data flow, visible figure modules, and the LaTeX formulas or PDF regions needed.
6. Carefully inspect every cropped method figure before writing slide text. Describe the modules, arrows, skip paths, legends, and branch names that are actually visible in the figure, such as HPA before BERFG, HH/FE inside Hedgehog Attention, or channel splitting in LKD.
7. If LaTeX source is available, use formulas from `.tex` files and render them into clean formula images with `scripts/render_latex_formulas.py`; use PDF formula crops only as a fallback.
8. Build the deck from the copied template. Replace content first; add, duplicate, or remove slides only after the default structure and formulas are mapped.
9. When the user asks for a speech script, or when a complete report package is expected, read `references/speaker-script-guide.md` and write a separate page-by-page script file next to the PPT, usually named `<deck-stem>-speaker-script.md`.
10. On Windows, read `references/windows-chinese-output.md` before writing Chinese-heavy scripts, Markdown, or PPT text. Avoid PowerShell pipeline patterns that corrupt Chinese text.
11. Run `scripts/inspect_pptx.py <deck.pptx>` on the draft and final deck to check slide count, text boxes, picture placement, font sizes, and possible placeholder leftovers. For script-only tasks, run `scripts/extract_slide_script_scaffold.py <deck.pptx>` when a quick slide outline is useful.
12. For formula-detail slides with editable variable text, run `scripts/check_pptx_subscripts.py <deck.pptx> --expect mlp,map,qk,fg,cg,sb,cb` or a paper-specific expectation list. Plain text extraction may show `Fmlp`; the acceptance signal is the PowerPoint run XML containing proper subscript/superscript baseline formatting.
13. Open or inspect the final deck when possible. Verify that every method-detail slide has a clear module figure, aligned formula renderings, editable variable descriptions with proper subscripts, and a left-to-right data-flow explanation.

## Default Deck Shape

Use 8-12 slides unless the user asks otherwise.

- Cover: paper title, Chinese title or task translation, venue/year, report date.
- Contents: 4 sections, usually research background and contributions, method, experiments, summary.
- Background and contributions: pair each important existing problem with the paper's solving idea or contribution.
- Method overview: show the full architecture first, then explain the data flow in plain language.
- Method details: use one slide per important module. Put the module figure at the top when available. In the lower area, place left-side step explanations and right-side formula renderings aligned row by row. Explain data flow and tensor/shape changes; do not use a generic paragraph when equations are available.
- Experiments: prioritize the experiment that best supports the claimed contribution. Use figures/tables from the paper, then explain what the viewer should notice.
- Summary: restate what the method does, why the design matters, and which evidence supports it. Include one important formula or mechanism only if it helps close the story.

## Language Rules

Write in direct, plain Chinese suitable for a group-meeting paper report.

- For paper-specific professional terms, use `abbreviation(full name)` the first time the term appears on each slide and each speaker-script section, for example `LKD(Large Kernel Distillation)`. Do not expand common generic abbreviations such as MLP, CNN, PSNR, or MACs unless the user asks.
- Use short explanatory sentences. Explain what the paper does and why it matters.
- Highlight only key terms, failure modes, module names, or decisive observations.
- Avoid promotional phrasing, exaggerated claims, and forced contrast sentences such as "不是 A，而是 B".
- Prefer "现有方法面临...", "本文提出...", "这一设计有助于...", "结果显示..." over slogan-like statements.
- When unsure, be honest about what the paper demonstrates and what remains a limitation.

## Speaker Script Rules

Write speaker scripts as oral explanation, not as slide text repeated in sentences. Use `references/speaker-script-guide.md` for detailed style and examples.

- Match one script section to each slide number and title.
- Start the cover slide with a natural greeting and paper title.
- For architecture slides, first say what the whole structure resembles or how it is divided, then name the main modules and their roles.
- For method slides, explicitly connect the narration to visible figure labels before explaining formulas. If the figure shows HH, FE, branch names, arrows, or bypasses, mention what those visible parts do.
- For method-detail slides, explain the process in order: first, next, then, finally. Define acronyms when they first appear.
- For formula slides, explain what the formula is doing and why it is introduced. Avoid reading every symbol unless the symbol is central.
- For experiment slides, explain how to read the figure or metric before stating the result.
- Keep the tone conversational, technically careful, and close to how a student would present in a lab meeting.

## Editing Guidance

Use `python-pptx` for text and layout edits when available. For formula-heavy pages, prefer formulas from LaTeX source or manually reconstructed LaTeX, rendered as clean images. Crop formulas from the paper only when LaTeX is unavailable or too risky to reconstruct.

For method pages, make formula assets first and design around them. If a paper has equations for a module, the PPT should show the relevant equations as clean formula renderings and explain them in nearby editable text. In explanatory text, use proper editable subscript/superscript formatting for variables such as `F_mlp`, `A_map`, and `C_fg`; do not flatten them into `Fmlp`, `Amap`, or `Cfg`.

When using `python-pptx`, formatted variable text usually requires splitting a variable into runs and setting the run's DrawingML `baseline` attribute. For example, display `F_mlp` as a normal `F` run followed by an editable `mlp` run with a negative baseline. Do not replace editable explanatory text with formula images just to get subscripts.

Preserve these SR template signals:

- 16:9 widescreen layout.
- Large centered top title with a thin horizontal rule below.
- Main titles around 32 pt, body text usually 16-20 pt, summary text around 24 pt.
- Chinese in Microsoft YaHei when available; English, abbreviations, and formulas may use Times New Roman.
- Black or near-black body text, deep red for emphasis, occasional blue only when it is already part of a paper figure.
- No decorative backgrounds. The page should feel like a clean academic explanation surface.
