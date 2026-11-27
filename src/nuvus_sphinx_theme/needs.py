"""Optional sphinx-needs presets in the NUVUS colours.

Graphviz and PlantUML draw needflow diagrams as images, so they cannot read CSS
variables. These presets take their colours from the brand primitives in
``tokens.json`` and are chosen to read on both the light and the dark page:
node fills are light brand tints with ``neutral.ink`` text, and edges are
``neutral.slate``, which holds contrast on paper and on night.

Use them in ``conf.py``::

    from nuvus_sphinx_theme.needs import NEEDS_TYPES, NEEDS_GRAPHVIZ_STYLES

    needs_types = NEEDS_TYPES
    needs_flow_engine = "graphviz"
    needs_graphviz_styles = NEEDS_GRAPHVIZ_STYLES
"""

from __future__ import annotations

# Brand primitives (tokens.json, color.primitive.*). Hex because Graphviz needs it.
CYAN_GLOW = "#1ad6ee"
CYAN_MIST = "#52c8cf"
CYAN_INK = "#00788a"
CYAN_DEEP = "#007486"
PAPER = "#f8fbfb"
SNOW = "#eaf0f1"
MIST = "#edf1f1"
LINE = "#d6dcdd"
SLATE = "#566368"
ASH = "#93a3a8"
INK = "#0d181c"
SUCCESS = "#4ec36f"
WARNING = "#f0b648"

NEEDS_TYPES: list[dict[str, str]] = [
    {"directive": "req", "title": "Requirement", "prefix": "REQ_", "color": CYAN_GLOW, "style": "rectangle"},
    {"directive": "spec", "title": "Specification", "prefix": "SPEC_", "color": CYAN_MIST, "style": "rectangle"},
    {"directive": "impl", "title": "Implementation", "prefix": "IMPL_", "color": SNOW, "style": "rectangle"},
    {"directive": "test", "title": "Test Case", "prefix": "TEST_", "color": SUCCESS, "style": "rectangle"},
]
"""The four classic need types, coloured with the brand primitives."""

NEEDS_GRAPHVIZ_STYLES: dict[str, dict[str, dict[str, str]]] = {
    # sphinx-needs merges this over its own "default" style, so every needflow gets it.
    "default": {
        "graph": {
            "bgcolor": "transparent",
            "fontname": "Geist, Helvetica, Arial, sans-serif",
            "fontcolor": SLATE,
            "pad": "0.2",
            "nodesep": "0.4",
            "ranksep": "0.5",
        },
        "node": {
            "fontname": "Geist, Helvetica, Arial, sans-serif",
            "fontsize": "11",
            "fontcolor": INK,
            "color": SLATE,
            "penwidth": "0.75",
            "style": "filled,rounded",
            "shape": "box",
            "margin": "0.21,0.11",
        },
        "edge": {
            "fontname": "Geist Mono, Menlo, monospace",
            "fontsize": "9",
            "fontcolor": SLATE,
            "color": SLATE,
            "penwidth": "0.75",
            "arrowsize": "0.6",
            "minlen": "2",
        },
    },
}
"""Graphviz styles for needflow: hairline edges, rounded nodes, transparent canvas."""

NEEDS_FLOW_CONFIGS: dict[str, str] = {
    "nuvus": f"""
        skinparam backgroundColor transparent
        skinparam defaultFontName Geist
        skinparam defaultFontColor {INK}
        skinparam ArrowColor {SLATE}
        skinparam ArrowFontColor {SLATE}
        skinparam ArrowThickness 0.75
        skinparam roundCorner 8
        skinparam shadowing false
        skinparam NodeBorderColor {SLATE}
        skinparam CardBorderColor {SLATE}
        skinparam ArtifactBorderColor {SLATE}
        skinparam FrameBorderColor {LINE}
        skinparam FrameFontColor {SLATE}
    """,
}
"""PlantUML preset for needflow (``:config: nuvus``)."""

__all__ = ["NEEDS_TYPES", "NEEDS_GRAPHVIZ_STYLES", "NEEDS_FLOW_CONFIGS"]
