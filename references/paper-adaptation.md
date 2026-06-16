# Paper Adaptation Guide

Use this guide when the target paper does not fit the SR deck exactly. Keep the SR visual style, then adjust the slide sequence to the paper's real structure.

## First Extract a Paper Fingerprint

Before editing slides, write a short internal outline:

- Task: what problem is the paper solving?
- Motivation: what is difficult or insufficient in prior work?
- Contributions: what are the two or three most important claims?
- Method map: what are the main modules and how data flows through them?
- Technical anchors: which formulas, losses, algorithms, or shape changes are worth showing?
- Evidence: which experiment most directly supports each contribution?
- Takeaway: what should the audience remember after the report?

For model papers, immediately follow the fingerprint with a formula/tensor audit. See `method-formula-workflow.md`.

## Default Structure

Use this when the paper is a standard model or algorithm paper.

1. Cover
2. Contents
3. Research background and contributions
4. Method overview
5. Method detail 1
6. Method detail 2
7. Experiments or interpretability
8. Summary

Add pages only when the paper needs them:

- Add a second background/contribution page when prior work has more than two major limitations.
- Add method detail pages for truly separate modules.
- Add an ablation page when the paper's claim depends on design choices.
- Add a comparison-results page when the main result is numerical and important.
- Add a limitations or discussion page only when requested or useful for a critical report.

## Adapting by Paper Type

### Model Architecture Papers

Keep the SR pattern almost unchanged. Use one overview page and one detail page per key module. Show tensor changes, attention paths, or loss terms where they explain the contribution.

### Theory or Optimization Papers

Keep the visual style but reduce figure dependence. Use a "motivation -> definition -> main result -> intuition -> experiment" flow. Put formulas in callout positions and explain each symbol only as much as the report needs.

### Dataset or Benchmark Papers

Replace method-detail pages with dataset construction, task definition, statistics, and benchmark protocol. Keep the evidence slide for examples and result tables.

### Survey Papers

Replace module pages with taxonomy pages. Use tables or structured diagrams, then reserve the summary for trends, open problems, and the presenter's perspective.

### System Papers

Use architecture, pipeline, performance bottleneck, evaluation, and summary. Keep each slide focused on one system question: what is built, where time goes, how performance is measured, and what tradeoff matters.

## Writing Patterns

Use these sentence patterns as starting points:

- "现有方法主要面临两个问题：..."
- "本文的核心思路是..."
- "整体流程上，输入首先经过...，随后...，最后..."
- "这一模块的作用是..."
- "图中可以看到..."
- "结果说明..."
- "因此，本文方法的优势主要来自..."

Use a modest tone. State what the paper shows, and avoid making claims broader than the reported experiments.

## Figure and Formula Handling

- Prefer original paper figures when they are readable.
- Crop formulas from the paper when exact math rendering is time-consuming.
- Place formulas beside the explanation that uses them.
- For method-detail slides, crop formulas before final layout. Use the formulas to drive the slide's text order.
- If a figure is too dense, crop the relevant region or redraw a simplified block diagram while keeping the original terminology.
- Never leave a figure without a short reading guide.
