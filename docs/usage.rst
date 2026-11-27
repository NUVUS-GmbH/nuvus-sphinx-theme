Getting started
===============

Install the theme next to Sphinx and, if you write requirements, sphinx-needs.

.. code-block:: bash

   pip install "nuvus-sphinx-theme[needs] @ git+https://github.com/NUVUS-GmbH/nuvus-sphinx-theme"

Enable the theme
----------------

Set the theme in ``conf.py``. Nothing else is required.

.. code-block:: python
   :caption: conf.py

   html_theme = "nuvus"
   html_theme_options = {
       "project_label": "Sphinx Theme",
       "repository_url": "https://github.com/NUVUS-GmbH/nuvus-sphinx-theme",
   }

.. note::

   When ``sphinx_needs`` is in ``extensions`` and ``needs_css`` is not set, the theme
   hands sphinx-needs its own stylesheet. Set ``needs_css`` yourself to opt out.

Theme options
-------------

.. list-table::
   :header-rows: 1
   :widths: 30 20 50

   * - Option
     - Default
     - What it does
   * - ``project_label``
     - project name
     - Text beside the NUVUS wordmark in the navbar.
   * - ``show_wordmark``
     - ``true``
     - Show the NUVUS wordmark, painted in ``foreground``.
   * - ``logo_url``
     - master doc
     - Where the wordmark links to.
   * - ``repository_url``
     - empty
     - Adds a repository button to the navbar.
   * - ``navigation_depth``
     - ``4``
     - Depth of the left navigation tree.
   * - ``show_toc``
     - ``true``
     - Show *On this page* on wide screens.
   * - ``default_mode``
     - ``system``
     - First theme for a new visitor: ``system``, ``light`` or ``dark``.
   * - ``footer_text``
     - empty
     - Extra footer text, HTML allowed.
   * - ``show_prev_next``
     - ``true``
     - Previous and next cards at the end of a page.

Light, dark and system
----------------------

The switch in the navbar offers light, dark and system. System follows the operating
system and is the default. The choice is stored in ``localStorage`` and applied before
the first paint, so a page never flashes the wrong theme.

.. tip::

   Press :kbd:`/` anywhere to jump to the search field.
