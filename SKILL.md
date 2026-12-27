---
name: scientific-plotting-constraints
description: >
  当用户提到科学绘图、图表美化、发表级图片、matplotlib、seaborn、plotly、
  ggplot2、pheatmap、ComplexHeatmap、热图、聚类热图、曼哈顿图、火山图、PCA、
  ROC、生存曲线或分子表型 QTL 图时，使用此 skill。覆盖 Python 和 R 生态中
  散点图、折线图、柱状图、箱线图、小提琴图、热图、聚类热图等各类科学图表。
  统一发表级样式：Arial 6 pt 字体（强制，须用 scripts/register_arial.py 注册并验证）、
  单面板 1.3×1.3 in、隐藏 top/right 边框、右侧无框图例、色觉友好配色，
  以及 tissue/stage/QTL 的固定颜色映射。
  生成代码前阅读本 skill，生成后逐条验证所有约束。
compatibility: >
  需要 Python（matplotlib、seaborn、plotly）或 R（ggplot2、pheatmap、
  ComplexHeatmap）环境。matplotlib 字体验证使用 bundled 的 Python 辅助函数；
  ggplot2 验证检查 theme 对象。若 ggplot2 出现兼容性问题，禁止修改 R 环境。
---

# Scientific Plotting Constraints — 发表级科学绘图约束

> **强制**：本 skill 所有约束必须在生成代码和最终输出中落实。科学绘图任务在执行前阅读本 skill，生成代码后逐条对照检查；未通过时修正代码再交付。

## 0. 绘图前确认

- 图表类型、语言（Python / R）、单/多面板、图例需求、输出格式（PNG/PDF/SVG）、DPI（默认 300）。
- 若涉及 tissue、stage、QTL 类型，先读取 `references/color_mappings.json`。

## 0.1 Script Layout — 脚本参数位置

**所有与 figure 相关的可调参数必须集中在脚本前部**，放在数据读取和绘图代码之前，便于快速修改和复用。包括但不限于：

- figure 尺寸（`figsize`、`width`、`height`）
- 字体大小（`fontsize`、`base_size`）
- panel 数量与排列（`ncols`、`nrows`、`ncol`）
- 点/线大小（`s`、`size`、`linewidth`）
- 输出文件名和 DPI
- 颜色映射表读取路径

禁止将这些参数分散在绘图代码中间或硬编码在多处。Python 脚本使用模块级常量；R 脚本使用脚本顶部变量赋值。

## 1. Fonts — 字体规范

**所有文字元素必须使用 Arial，显式设置为 6 pt，不加粗。Arial 是强制要求，不是优先级选项。**

| 元素 | 大小 | 字重 | 字体 |
|------|------|------|------|
| 标题 | 6 pt | normal | Arial |
| 轴标签 | 6 pt | normal | Arial |
| 刻度标签 | 6 pt | normal | Arial |
| 图例文字 | 6 pt | normal | Arial |
| 注释/其他文字 | 6 pt | normal | Arial |

**关键陷阱：仅在 rcParams 的 `font.sans-serif` 列表里写 "Arial" 不等于使用了 Arial。** 若 Arial 未注册进 matplotlib 的 fontManager（例如字体文件在 matplotlib 搜索路径之外），matplotlib 会**静默回退**到自带的 DejaVu Sans，无任何警告。因此：

- matplotlib：绘图前必须调用 `scripts/register_arial.py` 的 `register_arial()`。它会搜索常见系统路径（本集群为 `/usr/share/fonts/arial/ARIAL.TTF`）、注册字体、并验证解析结果确实是 Arial 文件；找不到时抛 RuntimeError。**禁止静默回退到其他字体**——Arial 确实不可用时，停止并报告用户。
- 全局 `rcParams` 仅作兜底，必须在每个元素上显式设置 6 pt；保存前调用 `scripts/verify_fonts.py` 中的 `verify_fonts(ax, legend)` 验证大小。
- ggplot2：在 theme 中显式设置 `axis.text`、`axis.title`、`legend.text`、`plot.title` 的 `size = 6`、`face = "plain"`、`family = "Arial"`；R 侧 Arial 不可用时同样停止并报告，禁止修改 R 环境。

## 2. Figure Dimensions — 图尺寸规范

| 布局 | 宽度 | 高度 |
|------|------|------|
| 单面板 | 1.3 in | 1.3 in |
| 单面板 + 右侧图例 | 1.8 in | 1.3 in |
| 多面板 | 1.3 × ncols | 1.3 × nrows |

多面板排版规则：
- panel 数量 ≤ 6 时，必须排成同一行（`nrows = 1`）。
- 总宽度 ≤ A4 宽度（8.27 in）。
- 多面板先按每个 panel 1.3×1.3 in 设置尺寸，优先保证单个 panel 的绘图区域大小；不要在未检查排版前预先放大 panel。
- 出现文本重叠时，先调整布局或旋转 xtick label；必要时再放大单个 panel 的尺寸，同时遵守总宽度限制。仍无法解决时，才允许将 tick labels 降至 4 pt，但标题、轴标签、图例仍保持 6 pt。
- 热图/聚类热图 `cellwidth = cellheight = 6` **pt**（若使用 inch 为单位，统一按 72 pt = 1 in 从 6 pt 换算，即 **6/72 in ≈ 0.0833 in**）。pheatmap 的 `cellwidth`/`cellheight` 以 pt 计，ComplexHeatmap 用 `unit(n * 6, "pt")` 或 `unit(n * 6 / 72, "in")`。cell 内 text annotation（如 cell 中显示数值）字体大小为 **4 pt**（pheatmap `fontsize_number = 4`，ComplexHeatmap cell/layer 文本 `gpar(fontsize = 4)`，seaborn `annot_kws = {'fontsize': 4}`），其余文字仍为 6 pt。总图尺寸按 `ncol × 6 / 72` 和 `nrow × 6 / 72`（in）再加注释边距计算。曼哈顿图宽度 ≤ 8 in，高度 ≈ 2 in。

## 3. Lines, Points and Axes

- 折线 `linewidth = 0.8`；散点 matplotlib `s=4`，ggplot2 `size=2`；辅助线 `linewidth = 0.5`。
- **X/Y 轴 spine 与 x/y tick 的线宽统一为 0.5 pt，禁止写成 0.5 mm。** matplotlib 的线宽单位是 pt，直接设置 `axes.linewidth = 0.5`、`xtick.major.width = 0.5`、`ytick.major.width = 0.5`。ggplot2 的 `element_line(linewidth)` 单位是 mm，必须写 `linewidth = 0.5 / .pt`（约 0.176 mm），不能直接写 `linewidth = 0.5`（那表示 0.5 mm）。
- 隐藏 top 和 right spine；刻度线朝外；matplotlib 保存用 `bbox_inches='tight'`；ggplot2 用 `theme(panel.border = element_blank())`。

## 4. Legend — 图例规范

- 无边框（`frameon=False`），位于面板右侧。
- matplotlib: `loc='center left', bbox_to_anchor=(1.02, 0.5), fontsize=6, handlelength=1, handletextpad=0.3`。
- ggplot2: `theme(legend.background = element_blank(), legend.position = "right")`。

## 5. Colors — 颜色规范

- 优先 ColorBrewer（Set1/Set2/Dark2/Paired）或色觉友好 colormap（viridis/RdBu_r/YlOrRd）。
- 固定映射统一从 `references/color_mappings.json` 读取；缺失值用 `#999999` 并打印警告，禁止随机配色。

### 5.1 Tissue / Stage / Sex / Strain

- **Tissue**: `json['tissues']['by_long_name']` 或 `['by_short_name']`（56 个组织，含 `category_cn`/`category_en` 字段）。
- **Tissue Category**: `json['tissue_categories']['by_cn']` 或 `['by_en']`（11 个组织类别固定颜色：脂肪组织、内分泌、循环系统、免疫系统、脑、生殖、消化、泌尿、呼吸、肌肉、皮肤）。按类别着色时使用类别颜色，类别内成员组织使用 `tissues` 颜色。
- **Stage**: `json['stages']['colors']` 和 `json['stages']['labels']`。原始 `stage1/st1/1`/`all` 等需标准化为 `"1"`–`"4"`/`"all"`，图上最终标签强制显示为 `D3`、`D28`、`D100`、`D220`、`All`；`all` 对应颜色 `#666666`。
- **Sex**: `json['sex']['colors']`（F/M）。
- **Strain**: `json['strain']['colors']`（LY/YL）。

### 5.2 QTL Type 与 Molecular Phenotype

- **数据映射**：`json['qtl_types']['by_abbreviation']` 提供 `abbreviation → {full_name, molecular_phenotype, qtl_label, phenotype_label, color, path}`。
- **颜色**：所有 QTL 类型与对应分子表型共用同一套颜色。
- **固定顺序**：`eQTL → eeQTL → isoQTL → enQTL → puQTL → stQTL → 3'aQTL → sQTL`。
- **标签选择**：
  - 数据为 QTL mapping 结果（含 QTL/cis-/association/significant 等）→ 使用 QTL 标签（`eQTL`、`eeQTL`…）。
  - 数据为分子表型自身定量（表达量、活性、比例等）→ 使用分子表型标签（`Gene`、`Exon`、`Isoform`、`Enhancer`、`Promoter`、`RNA stability`、`3'APA`、`Splicing`）。
  - 无法判断时向用户确认。
- 同一张图出现多种分子表型时，分类轴按 `Gene → Exon → Isoform → Enhancer → Promoter → RNA stability → 3'APA → Splicing` 从左到右排列。

### 5.3 LD Plot — 连锁不平衡图（固定映射）

- **参考变异位点（LD ref var）**：颜色 `#774187`，形状菱形（diamond），见 `json['ld']['ref_variant']`。
- **其他 SNP**：按与参考位点的 LD r² 分档着色，见 `json['ld']['bins']`（0.8–1.0 `#C84227`、0.6–0.8 `#DDB43A`、0.4–0.6 `#80B353`、0.2–0.4 `#29A1C3`、0–0.2 `#43388B`）。

## 6. Output — 输出规范

- 默认 DPI = 300，格式 PNG/PDF；文件名小写+下划线。
- 绘图完成后，为每张图写一份**中文读图说明（fig legend）**。其目的是帮助用户看懂图片，而非撰写论文投稿用的简短图注。优先在该图所属的说明文档中续写；若没有合适文档，则在图片输出目录创建 `figure_legends.md`。保留已有内容，并用图片文件名或图号标识每张图的说明。
- 逐项解释图中实际出现的元素：各 panel、坐标轴及单位、颜色、形状、线型、图例、注释、阈值、缩写分别表示什么；说明一个点、一条线或一个色块对应的数据对象及其数值含义，让用户无需阅读绘图代码也能读懂图片。
- 说明数值如何得到：数据来源、筛选和预处理、分组与汇总、归一化或转换、统计量、样本量及其定义、误差线和显著性标记的计算方式。涉及复杂计算时，按实际执行顺序详细列出输入、关键参数、公式或算法步骤及输出与图中元素的对应关系；简单计算可简述。只记录已核实的做法，无法确认的环节明确标注，禁止臆测。
- 在每张图的中文读图说明中单列**绘图数据来源**：写明实际读取的输入文件或数据集、使用的表格/字段；项目内文件给出相对于工作项目根目录的路径。若绘图读取的是中间结果，说明其上游原始数据来源或可追溯位置。
- 每张图的中文读图说明还必须注明生成该图的脚本路径，使用**相对于当前工作项目根目录**的路径（如 `scripts/plot_expression.py`），不要只写脚本文件名或绝对路径。若生成过程涉及多个脚本，列出直接生成图片的脚本及必要的上游脚本。

## 7. Post-Code Verification — 代码生成后检查

生成代码后逐条确认：
1. figure 相关参数（尺寸、字体、panel 数、点线大小、输出文件名、DPI 等）是否集中在脚本前部，未分散在绘图代码中。
2. **已调用 `register_arial()` 且无异常；实际解析的字体文件确认为 Arial（非 DejaVu Sans 回退）**；所有文字为 Arial 6 pt、不加粗；保存前已用 `verify_fonts()` 验证实际字体大小。
3. 单面板 1.3×1.3 in；多面板先保证每个 panel 1.3×1.3 in，≤6 时同一行；总宽度 ≤ 8.27 in；有图例时宽度 +0.5 in。
4. 文本重叠时先旋转/调整布局，再考虑放大单个 panel；仍无法解决时 tick labels 可降至 4 pt。
5. top/right spine 隐藏；X/Y 轴 spine 和 tick 线宽均为 **0.5 pt**（ggplot2 用 `0.5 / .pt` 换算，非 0.5 mm）；调用 `tight_layout()` 或等效；保存参数含 `dpi=300` 和 `bbox_inches='tight'`。
6. 图例无框、位于右侧。
7. 颜色色觉友好；tissue/stage/QTL/分子表型/LD 使用 `color_mappings.json` 固定映射。
8. stage 标签显示为 `D3/D28/D100/D220/All`；QTL/分子表型标签根据数据含义正确选择，不混淆。
9. 若使用 ggplot2 遇到兼容性问题，立即停止并报告用户，禁止安装/更新/卸载 R 包或修改 R 环境。
10. 每张图均有可通过图号或文件名对应的中文读图说明；已在合适文档中续写，或已创建 `figure_legends.md`；逐项解释图中元素，复杂计算过程有足够细节供用户追溯，并注明绘图数据来源及生成脚本相对于工作项目根目录的路径。

## 8. 语言特定模板

- Python 完整示例：`references/python-examples.md`
- R 完整示例：`references/r-examples.md`
- 字体验证脚本：`scripts/verify_fonts.py`
- **Arial 注册脚本（必用）：`scripts/register_arial.py`**

---

> **未通过时的处理**：如果生成的图表未满足上述任何一条约束，修正代码并重新执行，直到符合要求再交付给用户。
