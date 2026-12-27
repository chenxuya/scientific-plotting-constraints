# R (ggplot2 / pheatmap / ComplexHeatmap) Examples

> 使用这些模板前，先确认已阅读主 SKILL.md 中的所有约束。

---

## Parameter Block — 参数集中放置

所有与 figure 相关的可调参数应集中在脚本前部（加载包之后、数据读取之前），用变量赋值定义，避免分散在绘图代码中。

```r
# ============================================================
# 1. 可调参数（必须放在脚本前部）
# ============================================================
fig_width  <- 1.3          # 单面板宽度（in）
fig_height <- 1.3          # 单面板高度（in）
panel_width  <- 1.3        # 多面板单个 panel 宽度（in）
panel_height <- 1.3        # 多面板单个 panel 高度（in）
base_size  <- 6            # 所有文字大小（pt）
tick_size  <- 6            # tick labels 大小（pt）；冲突时可临时改为 4
line_width <- 0.8          # 折线宽度
point_size <- 2            # ggplot2 散点大小
aux_width  <- 0.5          # 误差线/辅助线宽度
axis_line_width_pt <- 0.5  # X/Y spine 与 tick 线宽（pt，不是 mm）
dpi        <- 300          # 输出分辨率
output_file <- "figure_1a.png"

# 是否包含右侧图例；若 TRUE，单面板宽度需 +0.5 in
has_right_legend <- FALSE
if (has_right_legend) {
  fig_width <- fig_width + 0.5
}

# ============================================================
# 2. 加载包与主题
# ============================================================
library(ggplot2)

theme_pub <- function() {
  theme_bw(base_size = base_size, base_family = "Arial") +
    theme(
      panel.border = element_blank(),
      panel.grid.major = element_blank(),
      panel.grid.minor = element_blank(),
      # element_line 的 linewidth 单位是 mm；除以 .pt 将 0.5 pt 换算为 mm
      axis.line = element_line(colour = "black", linewidth = axis_line_width_pt / .pt),
      axis.ticks = element_line(colour = "black", linewidth = axis_line_width_pt / .pt),
      axis.ticks.length = unit(2, "pt"),
      plot.title = element_text(size = base_size, face = "plain", hjust = 0.5),
      axis.title = element_text(size = base_size, face = "plain"),
      axis.text = element_text(size = tick_size, colour = "black"),
      legend.background = element_blank(),
      legend.position = "right",
      legend.text = element_text(size = base_size),
      legend.title = element_text(size = base_size),
      legend.key.size = unit(0.3, "cm"),
      legend.margin = margin(0, 0, 0, 0),
      plot.margin = margin(5, 5, 5, 5)
    )
}
```

---

## ggplot2 Global Theme — 全局主题

所有 ggplot2 绘图代码以以下主题函数开头：

```r
library(ggplot2)

theme_pub <- function() {
  theme_bw(base_size = 6, base_family = "Arial") +
    theme(
      panel.border = element_blank(),
      panel.grid.major = element_blank(),
      panel.grid.minor = element_blank(),
      # 0.5 pt，不是 0.5 mm；element_line 以 mm 计，必须除以 .pt
      axis.line = element_line(colour = "black", linewidth = 0.5 / .pt),
      axis.ticks = element_line(colour = "black", linewidth = 0.5 / .pt),
      axis.ticks.length = unit(2, "pt"),
      plot.title = element_text(size = 6, face = "plain", hjust = 0.5),
      axis.title = element_text(size = 6, face = "plain"),
      axis.text = element_text(size = 6, colour = "black"),
      legend.background = element_blank(),
      legend.position = "right",
      legend.text = element_text(size = 6),
      legend.title = element_text(size = 6),
      legend.key.size = unit(0.3, "cm"),
      legend.margin = margin(0, 0, 0, 0),
      plot.margin = margin(5, 5, 5, 5)
    )
}
```

---

## Single Panel — 单面板 1.3×1.3 in

```r
# 参数定义见上方 Parameter Block
p <- ggplot(df, aes(x = x, y = y)) +
  geom_line(linewidth = line_width, color = "#1f77b4") +
  labs(x = "X label", y = "Y label", title = "Title") +
  theme_pub()

ggsave(output_file, p, width = fig_width, height = fig_height, dpi = dpi, units = "in")
```

---

## Single Panel with Right Legend — 单面板 + 右侧图例

```r
p <- ggplot(df, aes(x = x, y = y, color = group)) +
  geom_point(size = 2) +
  scale_color_brewer(palette = "Set1") +
  labs(x = "X label", y = "Y label", title = "Title") +
  theme_pub() +
  theme(legend.position = "right")

ggsave("fig.png", p, width = 1.8, height = 1.3, dpi = 300, units = "in")
```

---

## Multiple Panels (facet) — 多面板

```r
# 参数定义见上方 Parameter Block
n_panels <- 6
ncols <- n_panels
nrows <- 1

p <- ggplot(df, aes(x = x, y = y)) +
  geom_line(linewidth = line_width) +
  facet_wrap(~ panel, ncol = ncols) +
  labs(x = "X label", y = "Y label", title = "Title") +
  theme_pub()

ggsave(output_file, p,
       width = panel_width * ncols, height = panel_height * nrows,
       dpi = dpi, units = "in")

# 若出现 x 轴文本重叠，优先在 theme_pub() 基础上增加旋转：
# p + theme(axis.text.x = element_text(angle = 45, hjust = 1))
# 仍重叠时，才将 tick labels 降至 4 pt：
# p + theme(axis.text = element_text(size = 4))
```

---

## Manhattan Plot — 曼哈顿图

```r
p <- ggplot(gwas, aes(x = BP_cum, y = -log10(P), color = CHR)) +
  geom_point(size = 2) +
  geom_hline(yintercept = -log10(5e-8), color = "red",
             linetype = "dashed", linewidth = 0.8) +
  labs(x = "Chromosome", y = "-log10(p)", title = "Manhattan Plot") +
  theme_pub() +
  theme(legend.position = "none")

ggsave("manhattan.png", p, width = 8, height = 2, dpi = 300, units = "in")
```

---

## Volcano Plot — 火山图

```r
p <- ggplot(res, aes(x = log2FoldChange, y = -log10(padj), color = sig)) +
  geom_point(size = 2) +
  scale_color_manual(values = c("NS" = "grey50", "Up" = "#d62728", "Down" = "#1f77b4")) +
  geom_vline(xintercept = c(-1, 1), linetype = "dashed", linewidth = 0.5, color = "grey50") +
  geom_hline(yintercept = -log10(0.05), linetype = "dashed", linewidth = 0.5, color = "grey50") +
  labs(x = expression(log[2]~Fold~Change), y = expression(-log[10]~adjusted~P),
       title = "Volcano Plot") +
  theme_pub() +
  theme(legend.position = "right")

ggsave("volcano.png", p, width = 1.8, height = 1.3, dpi = 300, units = "in")
```

---

## PCA Plot — PCA 图

```r
p <- ggplot(pca_df, aes(x = PC1, y = PC2, color = group, shape = group)) +
  geom_point(size = 2) +
  scale_color_brewer(palette = "Set1") +
  labs(x = "PC1", y = "PC2", title = "PCA") +
  theme_pub() +
  theme(legend.position = "right")

ggsave("pca.png", p, width = 1.8, height = 1.3, dpi = 300, units = "in")
```

---

## Heatmap with pheatmap

```r
library(pheatmap)

n_rows <- nrow(mat)
n_cols <- ncol(mat)
fig_width  <- n_cols * 6 / 72 + 1   # cell 6 pt = 6/72 in；+1 for labels
fig_height <- n_rows * 6 / 72 + 1

pheatmap(mat,
  cellwidth = 6,   # 单位 pt（pheatmap 定义），6 pt = 6/72 in ≈ 0.0833 in
  cellheight = 6,  # 单位 pt；与 6 pt 字体一致
  fontsize = 6,
  fontsize_row = 6,
  fontsize_col = 6,
  fontsize_number = 4,  # cell 内 text annotation（display_numbers = TRUE 时）4 pt
  border_color = NA,
  color = colorRampPalette(c("navy", "white", "firebrick3"))(50),
  filename = "heatmap.png",
  width = fig_width,
  height = fig_height,
  dpi = 300
)
```

---

## Cluster Heatmap with ComplexHeatmap

```r
library(ComplexHeatmap)

n_rows <- nrow(mat)
n_cols <- ncol(mat)
fig_width  <- n_cols * 6 / 72 + 2   # +2 for dendrogram/annotation
fig_height <- n_rows * 6 / 72 + 2

ht <- Heatmap(mat,
  width  = unit(n_cols * 6, "pt"),
  height = unit(n_rows * 6, "pt"),
  row_title_gp = gpar(fontsize = 6, fontface = "plain"),
  column_title_gp = gpar(fontsize = 6, fontface = "plain"),
  row_names_gp = gpar(fontsize = 6),
  column_names_gp = gpar(fontsize = 6),
  heatmap_legend_param = list(
    title_gp = gpar(fontsize = 6),
    labels_gp = gpar(fontsize = 6)
  ),
  # cell 内 text annotation（如 cell_fun/layer_fun 显示数值）用 gpar(fontsize = 4)
  col = colorRamp2(c(-2, 0, 2), c("navy", "white", "firebrick3"))
)

png("heatmap.png", width = fig_width, height = fig_height, units = "in", res = 300)
draw(ht)
dev.off()
```

---

## Tissue Color Mapping — 组织颜色映射

```r
library(jsonlite)

# 推荐：从 JSON 读取 tissue-color 映射
mapping <- read_json(
  "/home/chenxu/.kimi/skills/scientific-plotting-constraints/references/color_mappings.json"
)$tissues

# 按 long_name 或 short_name 查找
tissue_color <- unlist(mapping$by_long_name)
# tissue_color <- unlist(mapping$by_short_name)
missing_color <- mapping$missing_color

# 过滤数据中存在的 tissue，缺失的用灰色补全
present_tissues <- unique(df$tissue)
plot_colors <- tissue_color[present_tissues]
plot_colors[is.na(plot_colors)] <- missing_color

# 绘图
p <- ggplot(df, aes(x = x, y = y, color = tissue)) +
  geom_point(size = 2) +
  scale_color_manual(values = plot_colors) +
  labs(x = "X label", y = "Y label", title = "Tissue Plot") +
  theme_pub() +
  theme(legend.position = "right")

ggsave("tissue_plot.png", p, width = 1.8, height = 1.3, dpi = 300, units = "in")
```

也可从原始 `references/tissue_colors.txt` 读取：

```r
tissue_df <- read.delim(
  "/home/chenxu/.kimi/skills/scientific-plotting-constraints/references/tissue_colors.txt",
  stringsAsFactors = FALSE
)
tissue_color <- setNames(tissue_df$color, tissue_df$long_name)
```

---

## Stage Color Mapping — 阶段颜色映射

```r
library(jsonlite)

# 从 JSON 读取 stage-color 映射和显示标签
mapping <- read_json(
  "/home/chenxu/.kimi/skills/scientific-plotting-constraints/references/color_mappings.json"
)$stages
stage_colors <- unlist(mapping$colors)
stage_labels <- unlist(mapping$labels)  # c("1"="D3", "2"="D28", "3"="D100", "4"="D220", "all"="All")
missing_color <- mapping$missing_color

# 标准化 stage 列：stage1/st1/1 -> 1, stage2/st2/2 -> 2, ..., all/All/ALL -> all
# df$stage_key <- tolower(gsub("[^0-9a-zA-Z]", "", df$stage))
# df$stage_key <- ifelse(df$stage_key %in% c("all", "1", "2", "3", "4"), df$stage_key, NA)
# 将 stage 因子 levels 设为显示标签 D3/D28/D100/D220/All
# df$stage <- factor(df$stage_key, levels = names(stage_labels), labels = stage_labels)

p <- ggplot(df, aes(x = x, y = y, color = stage)) +
  geom_point(size = 2) +
  scale_color_manual(values = stage_colors, na.value = missing_color) +
  labs(x = "X label", y = "Y label", title = "Stage Plot") +
  theme_pub() +
  theme(legend.position = "right")

ggsave("stage_plot.png", p, width = 1.8, height = 1.3, dpi = 300, units = "in")
```

---

## QTL Type Color Mapping — 分子表型 QTL 颜色映射

```r
library(jsonlite)

# 从 JSON 读取 QTL 类型映射
mapping <- read_json(
  "/home/chenxu/.kimi/skills/scientific-plotting-constraints/references/color_mappings.json"
)$qtl_types

qtl_info <- mapping$by_abbreviation
qtl_labels <- unlist(mapping$qtl_labels)  # c("eQTL"="eQTL", "eeQTL"="eeQTL", ...)
missing_color <- mapping$missing_color

# 建立 abbreviation → color 向量
qtl_colors <- setNames(
  sapply(qtl_info, function(x) x$color),
  names(qtl_info)
)

# QTL 固定顺序：eQTL → eeQTL → isoQTL → enQTL → puQTL → stQTL → 3'aQTL → sQTL
QTL_ORDER <- c("eQTL", "eeQTL", "isoQTL", "enQTL", "puQTL", "stQTL", "3'aQTL", "sQTL")

# 将数据中的 QTL 类型列设为有序因子，自动按固定顺序排列
df$qtl_type <- factor(df$qtl_type, levels = QTL_ORDER)

# 过滤数据中存在的 QTL 类型，缺失的用灰色补全
present_qtls <- levels(df$qtl_type)[levels(df$qtl_type) %in% unique(df$qtl_type)]
plot_colors <- qtl_colors[present_qtls]
plot_colors[is.na(plot_colors)] <- missing_color

# 若存在未知 QTL 类型，打印警告
unknown <- setdiff(unique(df$qtl_type), names(qtl_colors))
if (length(unknown) > 0) {
  warning("Unknown QTL types: ", paste(unknown, collapse = ", "))
}

# QTL 图中显示 eQTL/eeQTL/... 简称
p <- ggplot(df, aes(x = x, y = y, color = qtl_type)) +
  geom_point(size = 2) +
  scale_color_manual(values = plot_colors, labels = qtl_labels[names(plot_colors)]) +
  labs(x = "X label", y = "Y label", title = "QTL Plot") +
  theme_pub() +
  theme(legend.position = "right")

ggsave("qtl_plot.png", p, width = 1.8, height = 1.3, dpi = 300, units = "in")
```

---

## Molecular Phenotype Color and Label — 分子表型颜色和标签

```r
library(jsonlite)

# 从 JSON 读取分子表型标签和颜色
mapping <- read_json(
  "/home/chenxu/.kimi/skills/scientific-plotting-constraints/references/color_mappings.json"
)$qtl_types

qtl_info <- mapping$by_abbreviation
phenotype_labels <- unlist(mapping$phenotype_labels)  # c("eQTL"="Gene", "eeQTL"="Exon", ...)
missing_color <- mapping$missing_color

# 建立 abbreviation → color 向量
phenotype_colors <- setNames(
  sapply(qtl_info, function(x) x$color),
  names(qtl_info)
)

# 分子表型固定顺序：Gene → Exon → Isoform → Enhancer → Promoter → RNA stability → 3'APA → Splicing
PHENOTYPE_ORDER <- c("eQTL", "eeQTL", "isoQTL", "enQTL", "puQTL", "stQTL", "3'aQTL", "sQTL")

# 数据中的分子表型列（可能直接用 Gene/Exon/... 或用简称 eQTL/eeQTL/...）
# df$phenotype <- factor(df$phenotype, levels = PHENOTYPE_ORDER)

present_phenotypes <- levels(df$phenotype)[levels(df$phenotype) %in% unique(df$phenotype)]
plot_colors <- phenotype_colors[present_phenotypes]
plot_colors[is.na(plot_colors)] <- missing_color

# 分子表型图中显示 Gene/Exon/Isoform/...
p <- ggplot(df, aes(x = x, y = y, color = phenotype)) +
  geom_point(size = 2) +
  scale_color_manual(
    values = plot_colors,
    labels = phenotype_labels[names(plot_colors)]
  ) +
  labs(x = "X label", y = "Y label", title = "Molecular Phenotype Plot") +
  theme_pub() +
  theme(legend.position = "right")

ggsave("phenotype_plot.png", p, width = 1.8, height = 1.3, dpi = 300, units = "in")
```

---

## Color Palette Reference — 推荐配色

```r
# ColorBrewer 期刊友好调色板
library(RColorBrewer)

display.brewer.all()
brewer.pal(8, "Set1")   # 分类数据
brewer.pal(8, "Set2")   # 柔和分类
brewer.pal(8, "Dark2")  # 深色分类
brewer.pal(9, "YlOrRd") # 连续数据

# 自定义柔和配色
colors_pub <- c("#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd", "#8c564b")
```

---

## Post-Save Verification — 保存后验证（ggplot2）

ggplot2 中字体大小由 theme 控制，保存后可通过检查 theme 对象确认：

```r
# 假设 p 为最终 ggplot 对象
th <- ggplot_build(p)$plot$theme

# 检查关键字体大小
stopifnot(
  th$plot.title$size == 6,      # title 6 pt
  th$axis.title$size == 6,      # axis title 6 pt
  th$axis.text$size == 6,       # tick labels 6 pt
  th$legend.text$size == 6      # legend text 6 pt
)
print("Font size verification passed")
```
