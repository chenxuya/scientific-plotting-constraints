#!/usr/bin/env python3
"""Plot tissue colors grouped by category, for visual review.

Reads ref/color_map_all_tissue.md (columns: 中文全称 | 颜色 | 英文全称 | 缩写 | 类别 | Category)
and draws each category as a row (category color block + label) with its
member tissues as colored squares labelled by abbreviation and Chinese name.
"""

import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

SKILL_SCRIPTS = "/share/home/chenxu/.kimi-code/skills/scientific-plotting-constraints/scripts"
sys.path.insert(0, SKILL_SCRIPTS)
from register_arial import register_arial  # noqa: E402
from verify_fonts import verify_fonts  # noqa: E402

# ---------------- figure parameters (adjust here) ----------------
COLOR_MAP_MD = "20260906.mqtl_coloc/ref/color_map_all_tissue.md"
OUT_PNG = "20260906.mqtl_coloc/results/tissue_category_color_preview.png"
DPI = 300
FONT_SIZE = 6
CELL_W = 0.52          # inches per tissue column
CELL_H = 0.66          # inches per category row
SQ = 0.34              # swatch square size (inches)
LABEL_COL_W = 1.75     # category label column width (inches)
MARGIN = 0.15          # outer margin (inches)

# category (中文) -> (English, hex color). Tableau-10 based, colorblind-aware.
CATEGORY_COLORS = {
    "脂肪组织": ("Adipose Tissue", "#F28E2B"),
    "内分泌": ("Endocrine", "#BAB0AC"),
    "循环系统": ("Circulatory System", "#E15759"),
    "免疫系统": ("Immune System", "#59A14F"),
    "脑": ("Brain", "#B07AA1"),
    "生殖": ("Reproductive", "#FF9DA7"),
    "消化": ("Digestive", "#EDC948"),
    "泌尿": ("Urinary", "#4E79A7"),
    "呼吸": ("Respiratory", "#76B7B2"),
    "肌肉": ("Muscle", "#9C755F"),
    "皮肤": ("Skin", "#D4A373"),
}
# -----------------------------------------------------------------

register_arial()
from matplotlib import font_manager as fm  # noqa: E402
fm.fontManager.addfont("/usr/share/fonts/google-noto-cjk/NotoSansCJK-Regular.ttc")
plt.rcParams.update({
    "font.family": ["Arial", "Noto Sans CJK JP"],
    "axes.linewidth": 0.5,
})


def parse_color_map(path):
    """Parse the markdown table into an ordered list of tissue dicts."""
    tissues = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line.startswith("|") or "颜色" in line or "---" in line:
                continue
            cols = [c.strip() for c in line.strip("|").split("|")]
            if len(cols) < 6:
                continue
            tissues.append({
                "cn": cols[0], "color": cols[1], "en": cols[2],
                "abbr": cols[3], "cat_cn": cols[4], "cat_en": cols[5],
            })
    return tissues


def text_color_for(bg_hex):
    r = int(bg_hex[1:3], 16) / 255
    g = int(bg_hex[3:5], 16) / 255
    b = int(bg_hex[5:7], 16) / 255
    luminance = 0.299 * r + 0.587 * g + 0.114 * b
    return "#FFFFFF" if luminance < 0.55 else "#222222"


def main():
    tissues = parse_color_map(COLOR_MAP_MD)

    # group by category, preserving first-appearance order
    cat_order = []
    cat_members = {}
    for t in tissues:
        if t["cat_cn"] not in cat_members:
            cat_members[t["cat_cn"]] = []
            cat_order.append(t["cat_cn"])
        cat_members[t["cat_cn"]].append(t)

    n_rows = len(cat_order)
    n_cols = max(len(v) for v in cat_members.values())

    width = LABEL_COL_W + n_cols * CELL_W + 2 * MARGIN
    height = n_rows * CELL_H + 2 * MARGIN
    fig = plt.figure(figsize=(width, height))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, width)
    ax.set_ylim(0, height)
    ax.axis("off")
    ax.title.set_fontsize(FONT_SIZE)
    ax.xaxis.label.set_fontsize(FONT_SIZE)
    ax.yaxis.label.set_fontsize(FONT_SIZE)
    ax.tick_params(labelsize=FONT_SIZE)

    for i, cat in enumerate(cat_order):
        y = height - MARGIN - (i + 1) * CELL_H  # top row first
        cat_en, cat_color = CATEGORY_COLORS[cat]

        # category color block + label
        ax.add_patch(Rectangle((MARGIN, y + 0.08), LABEL_COL_W - 0.12,
                               CELL_H - 0.16, facecolor=cat_color,
                               edgecolor="none"))
        tcol = text_color_for(cat_color)
        ax.text(MARGIN + (LABEL_COL_W - 0.12) / 2, y + CELL_H / 2 + 0.10,
                cat, ha="center", va="center", fontsize=FONT_SIZE,
                color=tcol, fontweight="normal")
        ax.text(MARGIN + (LABEL_COL_W - 0.12) / 2, y + CELL_H / 2 - 0.10,
                cat_en, ha="center", va="center", fontsize=FONT_SIZE,
                color=tcol, fontweight="normal")

        # member tissue swatches
        for j, t in enumerate(cat_members[cat]):
            x = MARGIN + LABEL_COL_W + j * CELL_W + (CELL_W - SQ) / 2
            ax.add_patch(Rectangle((x, y + CELL_H - SQ - 0.06), SQ, SQ,
                                   facecolor=t["color"], edgecolor="none"))
            ax.text(x + SQ / 2, y + CELL_H - SQ - 0.12, t["abbr"],
                    ha="center", va="top", fontsize=FONT_SIZE, color="#222222")
            ax.text(x + SQ / 2, y + 0.02, t["cn"],
                    ha="center", va="bottom", fontsize=FONT_SIZE, color="#222222")

    verify_fonts(ax)
    fig.savefig(OUT_PNG, dpi=DPI, bbox_inches="tight", facecolor="white")
    print(f"Saved: {OUT_PNG}")
    print("Category colors:")
    for cat in cat_order:
        print(f"  {cat}\t{CATEGORY_COLORS[cat][0]}\t{CATEGORY_COLORS[cat][1]}")


if __name__ == "__main__":
    main()
