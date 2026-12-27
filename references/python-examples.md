# Python (matplotlib / seaborn) Examples

> 使用这些模板前，先确认已阅读主 SKILL.md 中的所有约束。

---

## Parameter Block — 参数集中放置

所有与 figure 相关的可调参数应集中在脚本前部（导入之后、数据读取之前），用模块级常量定义，避免分散在绘图代码中。

```python
# ============================================================
# 1. 可调参数（必须放在脚本前部）
# ============================================================
FIG_WIDTH = 1.3            # 单面板宽度（in）
FIG_HEIGHT = 1.3           # 单面板高度（in）
PANEL_WIDTH = 1.3          # 多面板单个 panel 宽度（in）
PANEL_HEIGHT = 1.3         # 多面板单个 panel 高度（in）
FONT_SIZE = 6              # 所有文字大小（pt）
TICK_FONT_SIZE = 6         # tick labels 大小（pt）；冲突时可临时改为 4
LINE_WIDTH = 0.8           # 折线宽度
SCATTER_SIZE = 4           # matplotlib 散点大小
ERROR_LINE_WIDTH = 0.5     # 误差线/辅助线宽度（pt）
AXIS_LINE_WIDTH = 0.5      # X/Y spine 与 tick 线宽（pt，不是 mm）
DPI = 300                  # 输出分辨率
OUTPUT_FILE = 'figure_1a.png'

# 是否包含右侧图例；若 True，单面板宽度需 +0.5 in
HAS_RIGHT_LEGEND = False
if HAS_RIGHT_LEGEND:
    FIG_WIDTH += 0.5

# ============================================================
# 2. 导入与全局设置
# ============================================================
import matplotlib.pyplot as plt
import sys

# 强制 Arial（找不到抛 RuntimeError，禁止静默回退）；<SKILL_DIR> 替换为本 skill 路径
sys.path.insert(0, "<SKILL_DIR>/scripts")
from register_arial import register_arial
register_arial()

plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.sans-serif': ['Arial'],
    'font.size': FONT_SIZE,
    'axes.titlesize': FONT_SIZE,
    'axes.titleweight': 'normal',
    'axes.labelsize': FONT_SIZE,
    'xtick.labelsize': TICK_FONT_SIZE,
    'ytick.labelsize': TICK_FONT_SIZE,
    'legend.fontsize': FONT_SIZE,
    'axes.linewidth': AXIS_LINE_WIDTH,       # matplotlib 单位为 pt
    'xtick.major.width': AXIS_LINE_WIDTH,    # 0.5 pt，不是 0.5 mm
    'ytick.major.width': AXIS_LINE_WIDTH,
    'xtick.direction': 'out',
    'ytick.direction': 'out',
})
```

---

## Global Font Setup — 全局字体设置

所有 matplotlib 绘图代码以以下配置开头：

```python
import matplotlib.pyplot as plt
import matplotlib as mpl
import sys

# 强制 Arial：先注册再验证（找不到会抛 RuntimeError，禁止静默回退 DejaVu Sans）
sys.path.insert(0, "<SKILL_DIR>/scripts")  # 替换为本 skill 的 scripts 目录
from register_arial import register_arial
register_arial()

# 全局兜底（各元素仍需显式设置 6 pt）
plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.sans-serif': ['Arial'],
    'font.size': 6,
    'axes.titlesize': 6,
    'axes.titleweight': 'normal',
    'axes.labelsize': 6,
    'xtick.labelsize': 6,
    'ytick.labelsize': 6,
    'legend.fontsize': 6,
    'axes.linewidth': 0.5,       # X/Y spine 0.5 pt
    'xtick.major.width': 0.5,    # xtick 0.5 pt，不是 0.5 mm
    'ytick.major.width': 0.5,    # ytick 0.5 pt，不是 0.5 mm
    'xtick.direction': 'out',
    'ytick.direction': 'out',
})

# 保存前调用：验证实际字体大小
# 完整可复用版本见本 skill 的 scripts/verify_fonts.py；独立运行时可将该函数复制到脚本中
def verify_fonts(ax, legend=None):
    checks = {
        'title': ax.title.get_fontsize(),
        'xlabel': ax.xaxis.label.get_fontsize(),
        'ylabel': ax.yaxis.label.get_fontsize(),
        'xtick': ax.get_xticklabels()[0].get_fontsize() if ax.get_xticklabels() else None,
        'ytick': ax.get_yticklabels()[0].get_fontsize() if ax.get_yticklabels() else None,
    }
    expected = {'title': 6, 'xlabel': 6, 'ylabel': 6, 'xtick': 6, 'ytick': 6}
    for k, v in checks.items():
        if v is not None and not abs(v - expected[k]) < 1e-6:
            raise ValueError(f"Font size mismatch for {k}: got {v}, expected {expected[k]}")
    if legend is not None:
        for text in legend.get_texts():
            if text.get_fontsize() != 6:
                raise ValueError(f"Legend font size mismatch: got {text.get_fontsize()}, expected 6")
    print("Font size verification passed:", checks)
```

---

## Single Panel — 单面板 1.3×1.3 in

```python
# 参数定义见上方 Parameter Block
fig, ax = plt.subplots(figsize=(FIG_WIDTH, FIG_HEIGHT))
ax.plot(x, y, linewidth=LINE_WIDTH)
ax.set_xlabel('X label', fontsize=FONT_SIZE)
ax.set_ylabel('Y label', fontsize=FONT_SIZE)
ax.set_title('Title', fontsize=FONT_SIZE)
ax.tick_params(axis='both', which='major', labelsize=TICK_FONT_SIZE, direction='out')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
plt.tight_layout()
plt.savefig(OUTPUT_FILE, dpi=DPI, bbox_inches='tight')
```

---

## Single Panel with Right Legend — 单面板 + 右侧图例

```python
fig, ax = plt.subplots(figsize=(1.8, 1.3))   # +0.5 in for legend
ax.scatter(x, y, s=4, label='Group A', color='#1f77b4')
ax.set_xlabel('X label')
ax.set_ylabel('Y label')
ax.set_title('Title')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.tick_params(direction='out')
ax.legend(
    loc='center left',
    bbox_to_anchor=(1.02, 0.5),
    frameon=False,
    fontsize=6,
    handlelength=1,
    handletextpad=0.3
)
plt.tight_layout()
plt.savefig('fig.png', dpi=300, bbox_inches='tight')
```

---

## Multiple Panels — 多面板

```python
# 参数定义见上方 Parameter Block
N_PANELS = 6
ncols, nrows = N_PANELS, 1
fig_width = PANEL_WIDTH * ncols
fig_height = PANEL_HEIGHT * nrows  # 可适当增加使 panel 接近正方形

fig, axes = plt.subplots(nrows, ncols, figsize=(fig_width, fig_height))
for ax in axes.flat:
    ax.plot(x, y, linewidth=LINE_WIDTH)
    ax.set_xlabel('X label', fontsize=FONT_SIZE)
    ax.set_ylabel('Y label', fontsize=FONT_SIZE)
    ax.set_title('Title', fontsize=FONT_SIZE)
    ax.tick_params(axis='both', which='major', labelsize=TICK_FONT_SIZE, direction='out')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

# 若出现 xtick label 重叠，优先旋转；仍重叠时才降至 4 pt
# for ax in axes.flat:
#     ax.tick_params(axis='x', rotation=45)
#     ax.tick_params(axis='both', which='major', labelsize=4)

fig.tight_layout()
fig.savefig(OUTPUT_FILE, dpi=DPI, bbox_inches='tight')
```

---

## Manhattan Plot — 曼哈顿图

```python
fig, ax = plt.subplots(figsize=(8, 2))
ax.scatter(chr_pos, -np.log10(pval), s=4, c=colors)
ax.set_xlabel('Chromosome')
ax.set_ylabel('-log10(p)')
ax.set_title('Manhattan Plot')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.tick_params(direction='out')
ax.axhline(y=-np.log10(5e-8), color='red', linewidth=0.8, linestyle='--')
plt.tight_layout()
plt.savefig('manhattan.png', dpi=300, bbox_inches='tight')
```

---

## Box Plot / Bar Plot — 箱线图 / 柱状图

```python
fig, ax = plt.subplots(figsize=(1.3, 1.3))
ax.boxplot(data, widths=0.5)
ax.set_xlabel('Group')
ax.set_ylabel('Value')
ax.set_title('Title')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.tick_params(direction='out')
plt.tight_layout()
plt.savefig('fig.png', dpi=300, bbox_inches='tight')
```

---

## Violin Plot with Seaborn — Seaborn 小提琴图

```python
import seaborn as sns

fig, ax = plt.subplots(figsize=(1.3, 1.3))
sns.violinplot(data=df, x='group', y='value', palette='Set2', linewidth=0.5, ax=ax)
ax.set_xlabel('Group')
ax.set_ylabel('Value')
ax.set_title('Title')
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.tick_params(direction='out')
plt.tight_layout()
plt.savefig('violin.png', dpi=300, bbox_inches='tight')
```

---

## Heatmap with Seaborn — Seaborn 热图

```python
import seaborn as sns

n_rows, n_cols = mat.shape
fig_width = n_cols * 6 / 72 + 1   # cell 6 pt = 6/72 in；+1 for labels
fig_height = n_rows * 6 / 72 + 1

fig, ax = plt.subplots(figsize=(fig_width, fig_height))
sns.heatmap(
    mat,
    cmap='viridis',
    linewidths=0,
    annot=False,  # 若 annot=True，cell 内 text annotation 用 annot_kws={'fontsize': 4}
    cbar_kws={'shrink': 0.5},
    ax=ax
)
ax.set_title('Heatmap')
ax.set_xlabel('Columns')
ax.set_ylabel('Rows')
plt.tight_layout()
plt.savefig('heatmap.png', dpi=300, bbox_inches='tight')
```

---

## Color Palette Reference — 推荐配色

```python
# 期刊友好配色（柔和，黑白打印可区分）
colors_brewer = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', '#8c564b']
# 或直接使用 ColorBrewer
from matplotlib import cm
cmap = cm.get_cmap('Set2')
```

---

## Tissue Color Mapping — 组织颜色映射

```python
import json

# 推荐：从 JSON 读取 tissue-color 映射（AI 友好、已去重）
with open('/home/chenxu/.kimi/skills/scientific-plotting-constraints/references/color_mappings.json') as f:
    mapping = json.load(f)['tissues']

# 按 long_name 或 short_name 查找
tissue_color = mapping['by_long_name']
# tissue_color = mapping['by_short_name']
missing_color = mapping['missing_color']

# 使用：传入 matplotlib 或 seaborn
fig, ax = plt.subplots(figsize=(1.8, 1.3))
for tissue, group in df.groupby('tissue'):
    color = tissue_color.get(tissue, missing_color)  # 缺失 tissue 用灰色
    ax.scatter(group['x'], group['y'], s=4, color=color, label=tissue)

ax.legend(
    loc='center left', bbox_to_anchor=(1.02, 0.5),
    frameon=False, fontsize=6, handlelength=1
)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
plt.tight_layout()
plt.savefig('tissue_scatter.png', dpi=300, bbox_inches='tight')
```

也可从原始 `references/tissue_colors.txt` 读取：

```python
import pandas as pd

tissue_df = pd.read_csv(
    '/home/chenxu/.kimi/skills/scientific-plotting-constraints/references/tissue_colors.txt',
    sep='\t'
)
tissue_color = dict(zip(tissue_df['long_name'], tissue_df['color']))
```

---

## Stage Color Mapping — 阶段颜色映射

```python
import json

# 从 JSON 读取 stage-color 映射和显示标签
with open('/home/chenxu/.kimi/skills/scientific-plotting-constraints/references/color_mappings.json') as f:
    mapping = json.load(f)['stages']
stage_colors = mapping['colors']
stage_labels = mapping['labels']  # {"1": "D3", "2": "D28", "3": "D100", "4": "D220", "all": "All"}
missing_color = mapping['missing_color']

# 标准化 stage 列：stage1/st1/1 -> 1, stage2/st2/2 -> 2, ..., all/All/ALL -> all
# df['stage_key'] = df['stage'].astype(str).str.lower().str.extract(r'(\d+|all)')[0]
# df['stage_label'] = df['stage_key'].map(stage_labels)

fig, ax = plt.subplots(figsize=(1.8, 1.3))
for stage_key, group in df.groupby("stage_key"):
    color = stage_colors.get(stage_key, missing_color)
    label = stage_labels.get(stage_key, stage_key)  # 强制显示 D3/D28/D100/D220/All
    ax.scatter(group["x"], group["y"], s=4, color=color, label=label)

# 如果 x 轴有 stage 分类，也强制替换为显示标签 D3/D28/D100/D220/All
ax.set_xticklabels([stage_labels.get(str(x.get_text()), x.get_text()) for x in ax.get_xticklabels()])

ax.legend(
    loc="center left", bbox_to_anchor=(1.02, 0.5),
    frameon=False, fontsize=6, handlelength=1
)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
plt.tight_layout()
plt.savefig("stage_scatter.png", dpi=300, bbox_inches="tight")
```

---

## QTL Type Color Mapping — 分子表型 QTL 颜色映射

```python
import json
import warnings
import pandas as pd

# 从 JSON 读取 QTL 类型映射
with open('/home/chenxu/.kimi/skills/scientific-plotting-constraints/references/color_mappings.json') as f:
    mapping = json.load(f)['qtl_types']

qtl_info = mapping['by_abbreviation']
qtl_labels = mapping['qtl_labels']  # {"eQTL": "eQTL", "eeQTL": "eeQTL", ...}
missing_color = mapping['missing_color']

# 建立 qtl_type → color 字典
qtl_colors = {k: v['color'] for k, v in qtl_info.items()}

# QTL 固定顺序：eQTL → eeQTL → isoQTL → enQTL → puQTL → stQTL → 3'aQTL → sQTL
QTL_ORDER = ['eQTL', 'eeQTL', 'isoQTL', 'enQTL', 'puQTL', 'stQTL', "3'aQTL", 'sQTL']

# 将数据中的 QTL 类型列设为有序分类变量，自动按固定顺序排列
df['qtl_type'] = pd.Categorical(df['qtl_type'], categories=QTL_ORDER, ordered=True)

# 示例：按 QTL 类型绘制散点或柱状图（QTL 标签保持 eQTL/eeQTL/... 简称）
fig, ax = plt.subplots(figsize=(1.8, 1.3))
for qtl_type in QTL_ORDER:
    group = df[df['qtl_type'] == qtl_type]
    if group.empty:
        continue
    color = qtl_colors.get(qtl_type, missing_color)
    if qtl_type not in qtl_colors:
        warnings.warn(f"Unknown QTL type: {qtl_type}, using gray")
    label = qtl_labels.get(qtl_type, qtl_type)  # 显示 eQTL/eeQTL/... 简称
    ax.scatter(group['x'], group['y'], s=4, color=color, label=label)

ax.legend(
    loc='center left', bbox_to_anchor=(1.02, 0.5),
    frameon=False, fontsize=6, handlelength=1
)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
plt.tight_layout()
plt.savefig('qtl_scatter.png', dpi=300, bbox_inches='tight')
```

---

## Molecular Phenotype Color and Label — 分子表型颜色和标签

```python
import json
import pandas as pd

# 从 JSON 读取分子表型标签和颜色
with open('/home/chenxu/.kimi/skills/scientific-plotting-constraints/references/color_mappings.json') as f:
    mapping = json.load(f)['qtl_types']

qtl_info = mapping['by_abbreviation']
phenotype_labels = mapping['phenotype_labels']  # {"eQTL": "Gene", "eeQTL": "Exon", ...}
missing_color = mapping['missing_color']

# 建立 phenotype → color 字典
phenotype_colors = {abbr: info['color'] for abbr, info in qtl_info.items()}

# 分子表型固定顺序：Gene → Exon → Isoform → Enhancer → Promoter → RNA stability → 3'APA → Splicing
PHENOTYPE_ORDER = ['eQTL', 'eeQTL', 'isoQTL', 'enQTL', 'puQTL', 'stQTL', "3'aQTL", 'sQTL']

# 数据中的分子表型列（可能直接用 Gene/Exon/... 或用简称 eQTL/eeQTL/...）
# df['phenotype'] = df['phenotype'].map({'Gene': 'eQTL', 'Exon': 'eeQTL', ...})
df['phenotype'] = pd.Categorical(df['phenotype'], categories=PHENOTYPE_ORDER, ordered=True)

# 示例：按分子表型绘制表达量箱线图或柱状图（标签显示 Gene/Exon/Isoform/...）
fig, ax = plt.subplots(figsize=(1.8, 1.3))
for abbr in PHENOTYPE_ORDER:
    group = df[df['phenotype'] == abbr]
    if group.empty:
        continue
    color = phenotype_colors.get(abbr, missing_color)
    label = phenotype_labels.get(abbr, abbr)  # 强制显示 Gene/Exon/Isoform/...
    ax.scatter(group['x'], group['y'], s=4, color=color, label=label)

ax.legend(
    loc='center left', bbox_to_anchor=(1.02, 0.5),
    frameon=False, fontsize=6, handlelength=1
)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
plt.tight_layout()
plt.savefig('phenotype_scatter.png', dpi=300, bbox_inches='tight')
```

---

## Post-Save Verification — 保存后验证代码

```python
# 保存后打印验证信息
print(f"Figure size: {fig.get_size_inches()} inches (expected: 1.3 x 1.3)")
print(f"DPI: 300")
print(f"Top spine visible: {ax.spines['top'].get_visible()} (expected: False)")
print(f"Right spine visible: {ax.spines['right'].get_visible()} (expected: False)")

# 字体大小验证
print(f"Title fontsize: {ax.title.get_fontsize()} (expected: 6)")
print(f"X-label fontsize: {ax.xaxis.label.get_fontsize()} (expected: 6)")
print(f"Y-label fontsize: {ax.yaxis.label.get_fontsize()} (expected: 6)")
print(f"X-tick fontsize: {ax.get_xticklabels()[0].get_fontsize()} (expected: 6)")
print(f"Y-tick fontsize: {ax.get_yticklabels()[0].get_fontsize()} (expected: 6)")
```
