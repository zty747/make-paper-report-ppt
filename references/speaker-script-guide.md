# Speaker Script Guide

Use this guide when writing page-by-page speaker scripts for a paper report PPT. Store scripts as a separate Markdown file unless the user explicitly asks to embed them into PPT speaker notes.

## Output Format

Use one section per slide:

```markdown
# 逐页演讲稿

## 第 1 页：标题

大家好，今天我讲的论文题目是“...”。这篇论文主要关注...，具体来说是...

## 第 2 页：目录

这次汇报主要分为四个部分...
```

Keep the script aligned with the final deck. If slide titles change, update the script titles too.

## Voice and Style

The style should sound like a natural lab-meeting talk by a student who understands the paper.

- Use first-person presentation language: "大家好，今天我讲的论文题目是...", "接下来介绍...", "下面具体看一下...".
- Use plain explanatory connectors: "可以看出", "具体来说", "作者认为", "这里的作用是", "实验部分表明".
- Keep technical terms accurate, but explain them in ordinary language.
- Define module abbreviations when they first appear, then use abbreviations later.
- Mention shape changes, grouping rules, attention variants, and formula purposes when they help understanding.
- Include small honest comments when useful, such as code availability, experimental limitation, or a detail that may be confusing.
- Avoid reading slide bullets verbatim. The script should explain the slide.
- Avoid promotional language and forced contrast phrasing such as "不是 A，而是 B".

## Length Guide

- Cover slide: 1-2 sentences.
- Contents slide: 1 short sentence or omit if the user does not need a script for it.
- Background/contribution slide: 2-4 sentences. Explain the task, the existing problem, and how the paper responds.
- Method overview slide: 1 medium paragraph. Say what the whole architecture resembles, how it is divided, and what each part does.
- Method detail slide: 1-2 paragraphs. Walk through the module in order and explain formulas or shape changes near the point they are used.
- Experiment slide: 2-5 sentences. Explain how to read the result, then state what the result supports.
- Summary slide: 2-4 sentences. Restate the central idea and one practical or critical takeaway.

## Page Recipes

### Cover

Start directly:

- "大家好，今天我讲的论文题目是..."
- Add the task area and concrete problem: "是关于图像修复方面的，具体是..."
- If the paper has a clear motivation, add one short clause about it.

### Background and Contributions

Use the slide's problem-solution pairing:

- "这篇论文关注的问题是..."
- "现有方法主要有两个不足..."
- "针对这些问题，作者提出..."
- "这里可以看到，本文的贡献基本围绕...展开。"

Do not overstate novelty. Use "作者认为" when reporting the paper's claim.

### Method Overview

First give the viewer a mental map:

- "这是模型的架构图，可以看出整体结构和...比较相似。"
- "整个网络可以分为..."
- "其中...模块的作用是..."
- "接下来会分别介绍这些模块。"

The overview slide should prepare the audience for later detail slides.

### Method Detail

Use a process explanation:

- "接下来介绍一下...具体的流程。"
- "第一步..."
- "第二步..."
- "第三步..."
- "最后..."

For formulas, explain the operation:

- "这里引入线性注意力，主要是为了降低复杂度。"
- "去掉 softmax 后，需要让 q 和 k 保持非负，所以这里加了激活函数。"
- "这个操作可以理解为..."

For tensor or shape changes, explain why they happen:

- "这里先降维是为了减少计算开销。"
- "像素 shuffle 可以把通道维度的信息重排到空间维度，实现上采样。"

### Experiments

Lead with how to read the evidence:

- "实验部分主要看..."
- "可以注意到..."
- "消融实验表明..."
- "这个结果说明..."

If there is a weakness, add it plainly:

- "不过美中不足的一点是..."
- "这里论文没有进一步展示..."

## Style Examples

These examples are style anchors. Follow their natural explanatory rhythm; adapt the content to the actual paper and slide.

### Example: Cover

大家好，今天我讲的论文题目是“基于频域空间分组的恶劣天气去除”，是关于图像修复方面的，具体是修复因为恶劣天气条件而受损的图像。

大家好，今天我讲的论文题目是“动态聚类卷积神经网络”，作者针对普通卷积感受野小、无法建模长距离依赖的缺点，提出动态聚类卷积，将原有的卷积对象由空间上临近的像素变为语义上临近的像素。

### Example: Method Overview

这是模型的架构图，可以看出是典型的 U-Net 结构，整个网络可以分为一个编码器和一个解码器。编码器由频域特征提取块 SDP 和空间分组 Transformer 块 SGTB 堆叠而成，而解码器主要由 SGTB 块堆叠而成。SDP 模块的作用是在频域提取特征，并融合这些特征作为分组注意力的依据。SGTB 模块则利用 SDP 生成的退化感知特征产生分组掩码，在这个分组基础上做组内和跨组注意力。接下来会分别介绍这些模块。

这是模型的架构图，可以看出整体结构和 Swin Transformer 比较相似。这个网络前两个 stage 采用普通卷积，后两个 stage 采用动态聚类卷积。作者认为这样的设计一方面可以兼顾局部特征和全局特征，另一方面在较小的特征图，也就是 stage 3 和 stage 4 阶段进行聚类，不会带来过大的计算开销。

### Example: Method Detail

接下来介绍一下动态聚类卷积的具体流程。它用 L2 距离来衡量 patch 之间的相似性，具体来说就是为每个 patch 选出距离最近的 K 个 patch 来形成一个簇。每一个 patch 都会产生一个包含 K 个 patch 的簇，最后再对这些簇进行卷积。整个过程大致分为三步：第一步进行特征降维，为了降低计算复杂度，先将特征图展平，并对通道进行下采样；第二步进行全局聚类，计算全图所有 patch 两两之间的 L2 距离，并为每个 patch 找到语义最相似的 K 个邻居；第三步进行卷积，根据索引从原始特征图中汇聚簇内其他 patch 的向量，再用一维卷积完成融合。作者认为，通过这种方式可以实现基于语义的全局长距离建模。

在频域特征融合模块，作者引入了线性注意力，也就是去掉原来自注意力里的 softmax。这样可以先计算 K 转置乘 V，最后再乘 Q，复杂度就和像素个数成正比，而不是和像素个数的平方成正比。去掉 softmax 后，Q 和 K 的乘积无法保证非负性，所以线性注意力的做法是给 Q 和 K 加一个激活函数，让它们变成非负数，从而保留和注意力相近的分布特性。

### Example: Experiment and Comment

可以注意到，动态聚类卷积成功把语义相似的部分聚类到一起。作者认为这解决了普通卷积局部窗口的限制，赋予了卷积全局感受野。此外，这种先聚类的思想也在最近一些论文中出现，比如聚类和 Mamba 结合的方法。

实验部分表明，这个骨干网络在图像分类、目标检测、实例分割以及语义分割任务上，在同量级模型中都取得了比较好的性能。消融实验也表明，作者提出的动态聚类卷积模块涨点比较明显。不过美中不足的一点是，作者开源的代码链接目前还无法访问。

