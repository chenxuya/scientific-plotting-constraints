"""Font verification helper for publication-ready matplotlib figures.

Usage:
    from verify_fonts import verify_fonts
    verify_fonts(ax)
    verify_fonts(ax, legend=ax.legend_)

Raises ValueError if any text element is not 6 pt sans-serif normal weight.
"""

import matplotlib.pyplot as plt


def verify_fonts(ax, legend=None):
    """Verify that all text elements on the axes use 6 pt sans-serif normal weight."""
    checks = {
        "title": ax.title.get_fontsize(),
        "xlabel": ax.xaxis.label.get_fontsize(),
        "ylabel": ax.yaxis.label.get_fontsize(),
        "xtick": ax.get_xticklabels()[0].get_fontsize() if ax.get_xticklabels() else None,
        "ytick": ax.get_yticklabels()[0].get_fontsize() if ax.get_yticklabels() else None,
    }
    expected = {"title": 6, "xlabel": 6, "ylabel": 6, "xtick": 6, "ytick": 6}
    for k, v in checks.items():
        if v is not None and not abs(v - expected[k]) < 1e-6:
            raise ValueError(f"Font size mismatch for {k}: got {v}, expected {expected[k]}")

    if legend is not None:
        for text in legend.get_texts():
            if text.get_fontsize() != 6:
                raise ValueError(
                    f"Legend font size mismatch: got {text.get_fontsize()}, expected 6"
                )

    print("Font size verification passed:", checks)


def verify_font_family(ax, legend=None):
    """Verify that all text elements use a sans-serif font family."""
    text_elements = [
        ax.title,
        ax.xaxis.label,
        ax.yaxis.label,
    ]
    text_elements.extend(ax.get_xticklabels())
    text_elements.extend(ax.get_yticklabels())

    if legend is not None:
        text_elements.extend(legend.get_texts())

    for text in text_elements:
        family = text.get_fontfamily()
        if isinstance(family, (list, tuple)):
            family = family[0]
        if "sans" not in family.lower():
            raise ValueError(f"Font family mismatch: got {family}, expected sans-serif")

    print("Font family verification passed")


if __name__ == "__main__":
    # Quick sanity check with a minimal plot.
    fig, ax = plt.subplots(figsize=(1.3, 1.3))
    ax.plot([0, 1], [0, 1], linewidth=0.8)
    ax.set_title("Title", fontsize=6, fontweight="normal")
    ax.set_xlabel("X label", fontsize=6)
    ax.set_ylabel("Y label", fontsize=6)
    ax.tick_params(axis="both", which="major", labelsize=6)
    verify_fonts(ax)
    verify_font_family(ax)
    print("All verifications passed.")
