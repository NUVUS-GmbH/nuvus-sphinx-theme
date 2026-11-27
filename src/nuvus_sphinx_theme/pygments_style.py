"""An empty Pygments style.

Pygments writes literal colours into ``pygments.css``, and literal colours do not follow
the NUVUS theme switch. This style emits no colours at all; ``nuvus.css`` colours the
tokens with the semantic brand tokens instead, so code follows light and dark.
"""

from pygments.style import Style


class NuvusStyle(Style):
    name = "nuvus"
    background_color = "transparent"
    highlight_color = "transparent"
    line_number_color = "inherit"
    line_number_background_color = "transparent"
    styles = {}
