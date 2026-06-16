# Method Formula Workflow

Use this guide before making method-detail slides. A method page should be based on precise data flow, formulas, and tensor changes, not only on the paper abstract or figure caption.

## Required Method Audit

Before editing the PPT, write a short internal audit for each important module:

- Module name and where it appears in the paper.
- Visible figure labels, branches, arrows, skip paths, and legends that must be explained on the slide.
- Input tensor name and shape, if provided.
- Operations in order.
- Output tensor name and shape, if provided.
- Formula numbers or algorithm lines that define the module.
- LaTeX source for each formula when available.
- Which paper figure crop explains the module.
- Which rendered formula assets should appear on the slide.
- One oral explanation sentence for why the module exists.

If a module has equations, do not skip the equations. Prefer LaTeX source from `.tex` files or manually reconstructed LaTeX. Render formulas as clean images and place them near the text that explains them. Use PDF crops only as a fallback.

## Method Page Layout

Follow the SR-style formula-callout page:

- Top: module diagram or architecture crop from the paper.
- Lower left: 3-5 short explanation rows, written in data-flow order.
- Lower right: rendered formula images aligned with the corresponding explanation rows.
- Optional side legend: use only if the original figure includes important operators.

Before writing the lower-left text, read the crop itself. The text should name the blocks actually visible in the figure, not only the module names in the paper text. For example, if the crop shows `HH` and `FE`, explain them before or while explaining the corresponding formula; if the crop shows a branch bypass, explain why that branch is bypassing computation.

The lower-left text should explain:

1. Input and preprocessing.
2. Main transformation and shape change.
3. Attention/convolution/fusion operation.
4. Output and why the operation helps.

The lower-right formulas should be exact paper equations whenever possible. If LaTeX source is available, render it directly. If the formula is too complex for the local renderer, simplify only typography, not meaning.

## Formula Rendering Rules

- Prefer LaTeX formula rendering over PDF crops.
- Use `scripts/render_latex_formulas.py` or a project-local equivalent to render formulas to transparent PNG assets.
- Keep one conceptual formula per asset, so it can align with one explanation row.
- Use consistent font size and dark text. Avoid tiny, full-column formulas.
- If a formula is too wide, split it into two aligned assets or use a smaller but still readable font.
- Keep formula description text editable in PPT. Use formatted text runs for variables with subscripts/superscripts.
- Use PDF crops only when LaTeX source is missing or the formula cannot be rendered accurately.
- After building the deck, run `scripts/check_pptx_subscripts.py` with the expected variable suffixes for the paper. Plain text extraction may show `Fmlp`, but the PPT is acceptable only when the subscript text is an editable run with a non-zero baseline.

## Data-Flow Language

Use concrete transitions:

- "输入为 X，形状为..."
- "图中先出现 HPA 和 LM，说明进入主注意力模块前已经扩展了初始感受野。"
- "这里的 HH 表示 Hedgehog 映射，FE 表示特征增强，它们对应右侧公式中的特征映射项。"
- "首先通过...得到..."
- "这里将通道从 C 降到 C/2，是为了..."
- "接着计算 Q、K、V..."
- "这一项可以提前聚合，所以复杂度从 O(N²) 降到 O(N)。"
- "最后得到输出 F_out，并通过残差/拼接/卷积进入下一层。"

In PPT text, render variable names with editable subscripts: `F_mlp` should appear as `F` with subscript `mlp`, `A_map` as `A` with subscript `map`, and `C_fg` as `C` with subscript `fg`.

Avoid vague method descriptions such as "该模块增强特征表达" unless the slide has already shown how it does so.

## Slide Acceptance Checklist

Before considering a method slide done, verify:

- The slide shows the module crop or a faithful local crop from the paper.
- The text explains important visible labels in the crop, including branch names, reusable maps, bypasses, and figure legends.
- Each displayed formula has a nearby editable text explanation.
- Tensor names in the text match the paper.
- Subscripts/superscripts in explanatory text are formatted, not flattened.
- `scripts/check_pptx_subscripts.py` passes for important suffixes such as `mlp`, `map`, `qk`, `fg`, `cg`, `sb`, and `cb`.
- Shape changes are mentioned when the paper provides them.
- Paper-specific technical terms use `abbreviation(full name)` on first appearance per slide and per speaker-script section.
- The speaker script explains the same data flow as the slide.
- The slide can be understood without reading the full paper.
