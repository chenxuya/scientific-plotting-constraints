"""Mandatory Arial registration helper for publication-ready matplotlib figures.

Why this exists: naming "Arial" in rcParams["font.sans-serif"] is NOT enough.
If Arial is not registered in matplotlib's fontManager, matplotlib SILENTLY
falls back to the bundled DejaVu Sans with no warning. On systems where Arial
ships as raw TTFs outside matplotlib's search path (e.g. /usr/share/fonts/arial/
on this cluster), the font must be registered explicitly before plotting.

Usage:
    from register_arial import register_arial
    register_arial()            # raises RuntimeError if Arial is unavailable
    # then set rcParams / explicit element fonts as usual

register_arial() returns the resolved regular Arial font file path.
"""

import glob
import os

from matplotlib import font_manager as fm

# Candidate locations for Arial Regular, most likely first.
_CANDIDATES = [
    "/usr/share/fonts/arial/ARIAL.TTF",            # this cluster
    "/usr/share/fonts/arial/arial.ttf",
    "/usr/share/fonts/truetype/msttcorefonts/Arial.ttf",
    "/usr/share/fonts/TTF/Arial.ttf",
    "/Library/Fonts/Arial.ttf",                    # macOS
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "C:/Windows/Fonts/arial.ttf",                  # Windows
]

# Bold/italic companions registered when present (not required).
_COMPANION_GLOBS = [
    "/usr/share/fonts/arial/ARIALBD.TTF",
    "/usr/share/fonts/arial/ARIALI 1.TTF",
    "/usr/share/fonts/arial/ARIALBI 1.TTF",
]


def _is_real_arial(path):
    """True if the resolved file is an actual Arial TTF, not a fallback."""
    base = os.path.basename(path).lower()
    return "arial" in base


def register_arial(extra_paths=None):
    """Register Arial with matplotlib and verify it actually resolves.

    Raises RuntimeError if no real Arial font file can be found and registered.
    Never silently falls back to DejaVu Sans.
    """
    paths = list(extra_paths or []) + _CANDIDATES
    found = None
    for p in paths:
        if os.path.isfile(p):
            fm.fontManager.addfont(p)
            found = p
            break
    if found is None:
        # last resort: matplotlib may already know an Arial
        available = {f.name: f.fname for f in fm.fontManager.ttflist}
        if "Arial" in available:
            found = available["Arial"]
        else:
            raise RuntimeError(
                "Arial font file not found. Searched: "
                + "; ".join(paths)
                + ". Provide the path via register_arial(extra_paths=[...]) "
                "or install Arial. Do NOT fall back to DejaVu Sans silently."
            )
    for g in _COMPANION_GLOBS:
        if os.path.isfile(g):
            fm.fontManager.addfont(g)

    resolved = fm.findfont(fm.FontProperties(family="Arial"))
    if not _is_real_arial(resolved):
        raise RuntimeError(
            f"Arial was registered but font resolution returned {resolved}, "
            "which is a fallback font, not Arial. Check font registration."
        )
    print(f"Arial registered and verified: {resolved}")
    return resolved


if __name__ == "__main__":
    register_arial()
