# NUVUS Sphinx theme

A Sphinx theme in the NUVUS corporate design, with first-class styling for
[sphinx-needs](https://sphinx-needs.readthedocs.io).

- Colours, type, radii, spacing and shadows come from the NUVUS brand tokens
  (`tokens.css`, generated in the [brand](https://github.com/NUVUS-GmbH/brand) repo).
- Light, dark and system, with system as the default. The choice is applied before
  the first paint.
- Geist and Geist Mono, self-hosted. The NUVUS wordmark is painted with `foreground`
  through a CSS mask, so it follows the theme.
- sphinx-needs: need cards, meta data, tags, links, collapse buttons, need styles,
  needtables (plain and interactive), needlists and needflows.

## Install

```sh
pip install "nuvus-sphinx-theme[needs] @ git+https://github.com/NUVUS-GmbH/nuvus-sphinx-theme"
```

## Use

```python
# conf.py
html_theme = "nuvus"
html_theme_options = {
    "project_label": "Sphinx Theme",
    "repository_url": "https://github.com/NUVUS-GmbH/nuvus-sphinx-theme",
}
```

| Option | Default | What it does |
| --- | --- | --- |
| `project_label` | project name | Text beside the wordmark in the navbar |
| `show_wordmark` | `true` | Show the NUVUS wordmark |
| `logo_url` | master doc | Where the wordmark links to |
| `repository_url` | empty | Adds a repository button to the navbar |
| `navigation_depth` | `4` | Depth of the left navigation tree |
| `navigation_includehidden` | `true` | Include hidden toctrees in the navigation |
| `show_toc` | `true` | Show *On this page* on wide screens |
| `default_mode` | `system` | First theme for a new visitor: `system`, `light` or `dark` |
| `footer_text` | empty | Extra footer text, HTML allowed |
| `show_prev_next` | `true` | Previous and next cards at the end of a page |
| `show_source_link` | `false` | A "View source" link at the end of a page |

## sphinx-needs

With `sphinx_needs` in `extensions` and no `needs_css` in `conf.py`, the theme hands
sphinx-needs its own stylesheet. Nothing else is needed for needs, needtables and
needlists.

Graphviz and PlantUML draw needflows as images, which cannot read CSS variables. Use
the presets for brand-coloured diagrams that read on both light and dark pages:

```python
from nuvus_sphinx_theme.needs import NEEDS_GRAPHVIZ_STYLES, NEEDS_TYPES

extensions = ["sphinx.ext.graphviz", "sphinx_needs"]
graphviz_output_format = "svg"

needs_types = NEEDS_TYPES
needs_flow_engine = "graphviz"
needs_graphviz_styles = NEEDS_GRAPHVIZ_STYLES
```

`NEEDS_FLOW_CONFIGS` holds a PlantUML preset (`:config: nuvus`) for the PlantUML engine.

Each need gets an accent bar on its left edge. `req`, `spec`, `impl` and `test` have
their own; other types use `primary`. Give your own types one in a custom stylesheet:

```css
table.need.needs_type_risk { --nv-need-accent: var(--warning); }
```

To use your own `needs_css` and still start from the NUVUS one, copy
`nuvus_sphinx_theme.NEEDS_CSS` and point `needs_css` at your copy.

### Status colours

The brand defines `success` and `warning` as status colours and no danger colour.
sphinx-needs' `green` style maps to `success`, `yellow` to `warning`, `blue` to
`primary`, and `red` also maps to `warning`. If the brand gains a danger token, map it
in `src/nuvus_sphinx_theme/assets/nuvus-needs.css`.

## Develop

```sh
uv venv && uv pip install -e ".[docs]"
.venv/bin/sphinx-build -b html docs docs/_build/html
```

The demo in `docs/` exercises the typography, admonitions, code, tables and every
sphinx-needs element.

### Brand updates

The theme vendors `tokens.css`, the fonts and the logo files from the brand repo.
After a brand change, with the brand checked out next to this repo:

```sh
python scripts/sync_brand.py
```

Do not add a literal colour to the stylesheets: take it from a token, so it follows the
theme switch. Tints are `color-mix(in oklab, <token> N%, …)`; use `oklab`, not `oklch`,
because the brand's white has a hue of 0 and `oklch` mixes would drift towards pink.

## Licence

Logo files are NUVUS property. Geist and Geist Mono are under the SIL Open Font
License (`src/nuvus_sphinx_theme/theme/nuvus/static/fonts/OFL.txt`).
