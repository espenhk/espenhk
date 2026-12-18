"""Recolour the language donut in the 3D contribution SVG with the Starfleet palette.

github-profile-3d-contrib always uses GitHub's language colours. Each language's
colour appears in its legend square (fill="#rrggbb" class="stroke-bg") and its
donut slice (style="fill: #rrggbb;"). This maps them, in legend (rank) order,
onto Starfleet's category colours; "other" stays muted.

Usage: python starfleet_pie.py path/to/profile.svg   (rewrites the file in place)
"""
import re
import sys

PALETTE = ["#ff9f1c", "#cc99ff", "#99ccff", "#e8655a", "#ffcc99"]  # accent, secondary, tertiary, highlight, warm
OTHER = "#5a5a6a"
OTHER_SOURCE = "#444444"  # the tool's colour for "other"

LEGEND = re.compile(r'<rect [^>]*?fill="(#[0-9a-fA-F]{6})" class="stroke-bg"')


def recolour(svg: str) -> str:
    sources = list(dict.fromkeys(c.lower() for c in LEGEND.findall(svg)))
    if not sources:
        raise SystemExit("no language legend found: the SVG layout may have changed")
    mapping, ranked = {}, [c for c in sources if c != OTHER_SOURCE]
    for i, colour in enumerate(ranked):
        mapping[colour] = PALETTE[i % len(PALETTE)]
    if OTHER_SOURCE in sources:
        mapping[OTHER_SOURCE] = OTHER

    def swap(m: re.Match) -> str:
        new = mapping.get(m.group(2).lower())
        return f"{m.group(1)}{new}{m.group(3)}" if new else m.group(0)

    svg = re.sub(r'(fill=")(#[0-9a-fA-F]{6})(" class="stroke-bg")', swap, svg)
    return re.sub(r'(style="fill: )(#[0-9a-fA-F]{6})(;")', swap, svg)


if __name__ == "__main__":
    path = sys.argv[1]
    with open(path, encoding="utf-8") as f:
        svg = f.read()
    with open(path, "w", encoding="utf-8") as f:
        f.write(recolour(svg))
