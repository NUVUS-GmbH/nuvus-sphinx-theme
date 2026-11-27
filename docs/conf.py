"""Demo and reference docs for the NUVUS Sphinx theme."""

from nuvus_sphinx_theme.needs import NEEDS_GRAPHVIZ_STYLES, NEEDS_TYPES

project = "NUVUS Sphinx Theme"
author = "NUVUS GmbH"
copyright = "2026, NUVUS GmbH"
version = release = "0.1.0"

extensions = [
    "sphinx.ext.graphviz",
    "sphinx_needs",
]

html_theme = "nuvus"
html_title = "NUVUS Sphinx Theme"
html_theme_options = {
    "project_label": "Sphinx Theme",
    "repository_url": "https://github.com/NUVUS-GmbH/nuvus-sphinx-theme",
}

graphviz_output_format = "svg"

# sphinx-needs, in the NUVUS colours
needs_types = NEEDS_TYPES
needs_flow_engine = "graphviz"
needs_graphviz_styles = NEEDS_GRAPHVIZ_STYLES
needs_fields = {"priority": {"description": "How urgent the need is.", "nullable": True}}
needs_build_json = False
