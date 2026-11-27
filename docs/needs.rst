sphinx-needs
============

The theme styles every sphinx-needs element: need cards, their meta data, links,
collapse buttons, needtables, needlists and needflows. Use the presets in
``nuvus_sphinx_theme.needs`` so diagrams use the brand colours too.

.. code-block:: python
   :caption: conf.py

   from nuvus_sphinx_theme.needs import NEEDS_GRAPHVIZ_STYLES, NEEDS_TYPES

   extensions = ["sphinx.ext.graphviz", "sphinx_needs"]
   graphviz_output_format = "svg"

   needs_types = NEEDS_TYPES
   needs_flow_engine = "graphviz"
   needs_graphviz_styles = NEEDS_GRAPHVIZ_STYLES

A need
------

.. req:: Show the battery state of charge
   :id: REQ_DEMO_001
   :status: open
   :tags: battery; hmi
   :priority: high

   The instrument cluster **shall** show the state of charge of the traction battery
   in steps of one percent.

.. spec:: State of charge widget
   :id: SPEC_DEMO_001
   :status: in progress
   :links: REQ_DEMO_001
   :tags: hmi

   The widget reads ``soc_percent`` from the BMS frame ``0x3A1`` and renders it
   as an arc gauge. Values outside ``0..100`` render as ``--``.

.. test:: Gauge renders 0, 50 and 100 percent
   :id: TEST_DEMO_001
   :status: passed
   :links: SPEC_DEMO_001
   :collapse: true

   Feed the three values and compare the rendered frame with the golden image.

Styles
------

Set ``:style:`` on a need to mark it. The colour styles map to brand status tokens:
``green`` is ``success``, ``yellow`` is ``warning`` and ``blue`` is ``primary``.

.. req:: A requirement marked green
   :id: REQ_DEMO_002
   :style: green
   :status: implemented

   Shown with the ``green`` style.

.. req:: A requirement marked yellow
   :id: REQ_DEMO_003
   :style: yellow
   :status: in review

   Shown with the ``yellow`` style.

.. req:: A requirement in the discreet style
   :id: REQ_DEMO_004
   :style: discreet

   Shown with the ``discreet`` style.

Needtable
---------

.. needtable::
   :filter: id.startswith("REQ_DEMO") or id.startswith("SPEC_DEMO") or id.startswith("TEST_DEMO")
   :columns: id;title;type;status;tags;outgoing
   :style: table

Interactive needtable
---------------------

.. needtable::
   :columns: id;title;status;priority
   :style: datatables

Needlist
--------

.. needlist::
   :filter: type == "req"

Needflow
--------

.. needflow::
   :filter: id.endswith("001")
   :show_link_names:
