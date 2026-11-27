"""NUVUS Sphinx theme.

Use it with ``html_theme = "nuvus"``. When sphinx-needs is loaded and ``needs_css`` is
not set in ``conf.py``, the theme points sphinx-needs at its own stylesheet, so needs,
needtables and needflows follow the NUVUS look in light and dark.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from sphinx.application import Sphinx

__version__ = "0.1.0"

PACKAGE_DIR = Path(__file__).parent
THEME_DIR = PACKAGE_DIR / "theme" / "nuvus"
NEEDS_CSS = PACKAGE_DIR / "assets" / "nuvus-needs.css"


def get_html_theme_path() -> str:
    """Return the directory that holds the ``nuvus`` theme (legacy API)."""
    return str(THEME_DIR.parent)


def _user_set(app: Sphinx, name: str) -> bool:
    raw = getattr(app.config, "_raw_config", {})
    return name in raw or name in getattr(app.config, "overrides", {})


def _apply_needs_defaults(app: Sphinx, *_: Any) -> None:
    """Give sphinx-needs the NUVUS stylesheet unless conf.py chose one."""
    if "sphinx_needs" not in app.extensions:
        return
    if not _user_set(app, "needs_css"):
        app.config.needs_css = str(NEEDS_CSS)


def setup(app: Sphinx) -> dict[str, Any]:
    app.add_html_theme("nuvus", str(THEME_DIR))

    # Listed in ``extensions``: we are set up before config-inited.
    # Loaded only as a theme: we are set up during builder init, before builder-inited.
    # sphinx-needs reads ``needs_css`` at env-updated, so either hook is early enough.
    app.connect("config-inited", _apply_needs_defaults)
    app.connect("builder-inited", _apply_needs_defaults)

    return {
        "version": __version__,
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }
