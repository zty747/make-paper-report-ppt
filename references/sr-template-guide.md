# SR Template Guide

Use this guide after copying `assets/SR-template.pptx`. It summarizes the SR deck's reusable design logic and the role of each page.

## Template Signals

- Canvas: 16:9 widescreen.
- Structure: 8-page paper report deck.
- Visual tone: white background, centered title band, thin horizontal divider, black body text, restrained dark red emphasis.
- Font pattern: top titles are bold and about 32 pt. Body explanations are usually 16-20 pt. Summary text is larger, around 24 pt. Chinese text uses Microsoft YaHei where available; English terms and formulas often use Times New Roman.
- Content density: each slide has one job. Long paragraphs are allowed when they are explanatory, but they should be broken into meaningful clauses and supported by figures.
- Emphasis: highlight a few important words inside the sentence. Use red for concrete failure modes or central terms, not for decoration.

## Page-by-Page Reading

### Slide 1: Cover

Role: introduce the paper clearly before any technical content.

Design:
- Large English paper title centered in the upper half.
- Chinese title or task translation beneath it.
- Venue and year below the translation.
- Thin divider line separates title block from date.
- Date is centered near the lower half.

Reusable rule:
- Keep the title authoritative and uncluttered. Do not add method diagrams to the cover unless the user requests a more visual first page.

### Slide 2: Contents

Role: set the report's route.

Design:
- Top title "目录" in the standard title band.
- Four large numbered section items centered vertically.
- No extra explanation.

Reusable rule:
- Keep contents to 3-5 sections. For most papers, use "研究背景与本文贡献", "方法介绍", "实验验证", "总结".

### Slide 3: Research Background and Contributions

Role: connect existing problems to the paper's solving ideas.

Design:
- Intro sentence defines the task and names the broad challenge.
- Left side lists existing problems, such as spatial-domain limitations and frequency-domain limitations.
- Middle uses a small heading, "解决思路(创新点/贡献)".
- Right side presents the corresponding paper idea or contribution.
- The slide uses paired reasoning: each problem should have a nearby solution idea.
- Important failure phrases are highlighted in red, for example "高频纹理模糊" or "梯度下降方向上的不一致性较大".

Reusable rule:
- Write this slide as "现有问题 -> 本文解决思路". Use two or three pairs. If the paper has many contributions, keep only the ones that explain the method story.

### Slide 4: Method Overview

Role: show the whole method before explaining any module.

Design:
- Large architecture figure occupies most of the slide.
- Explanatory text sits below the figure.
- Text explains the data flow in the order a viewer sees it: input, shallow features, repeated groups or modules, reconstruction, supervision/loss.

Reusable rule:
- The first method slide should answer "the model generally works like this". Avoid diving into formulas here. Use module names only when they will reappear on detail slides.

### Slide 5: Method Detail, Formula Callouts

Role: explain a module step by step.

Design:
- Paper module figure is placed at the top.
- Left side contains short process explanations in four horizontal rows.
- Right side contains cropped formulas or operator snippets aligned with the matching explanation row.
- The explanations follow a process rhythm: first do X, then generate Y, then apply attention/modulation, finally restore or output.

Reusable rule:
- For a module with equations, first audit the module's data flow, tensor names, shape changes, and formula numbers. Then place formulas on the right and keep the natural-language explanation on the left. The formula image should support the text at the same height, so the viewer can read across the page.
- Do not replace formula-callout rows with a single generic paragraph. The slide should show how the data moves through the module.

### Slide 6: Method Detail, Shape Change and Local Comparison

Role: explain another module through figure comparison and tensor/shape changes.

Design:
- Top region contains the module figure and a related block or comparison figure.
- Lower half is split into two parts by a vertical divider.
- Left lower part gives a simple conceptual relation, such as similarity to a known module or what an operation means.
- Right lower part walks through input, feature extraction, reshape, and attention. Small formulas are placed near the relevant step.

Reusable rule:
- Use this layout when a module needs both intuition and tensor-shape explanation. Keep the left side for conceptual explanation and the right side for exact operations.

### Slide 7: Experiment or Interpretability

Role: present one strong piece of evidence and explain what it shows.

Design:
- Paper figure occupies the upper half.
- Explanation text occupies the lower half.
- The text first explains how to read the figure or metric, then states the observation.
- The tone is interpretive and concrete, such as "红色区域的扩散面积" and "更充分的上下文信息".

Reusable rule:
- Do not paste a table or figure without a reading guide. Tell the viewer what the metric or visual cue means, then state what result supports the method.

### Slide 8: Summary

Role: close the report with the method's core idea and a compact technical anchor.

Design:
- Large summary paragraph in the center.
- A subtle large shape or blank band gives the summary visual weight.
- A bottom line introduces one important formula or loss, with the formula image below or beside it.

Reusable rule:
- Summarize the method in one or two sentences, then clarify one technical detail that helps the audience remember the contribution. Avoid adding new evidence that has not been introduced earlier.

## General Layout Recipes

- Title band: place the title near the top center, then a thin divider line under it.
- Figure-first method slide: use the paper's figure as the main object and keep text below.
- Pairing slide: left problem, middle transition label, right solution. Use it for background and contribution.
- Formula callout slide: top module figure, lower-left text explanation, lower-right formula crop, aligned row by row.
- Evidence slide: top figure, bottom explanation.
- Summary slide: central paragraph plus one compact technical anchor.

## Highlighting Rules

- Highlight one to three phrases per slide.
- Highlight concrete terms: module names, key failure modes, important observations, and central mechanisms.
- Avoid highlighting whole sentences.
- Use emphasis to help scanning. It should tell the viewer where the argument turns.
