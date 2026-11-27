Typography and elements
=======================

The theme sets text in Geist and code in Geist Mono, both self-hosted. Headings use
weight 500 with a slight negative tracking; the interface stays a hairline.

Headings
--------

Third level
~~~~~~~~~~~

Fourth level
^^^^^^^^^^^^

Body text can carry *emphasis*, **strong text**, ``inline code``, :kbd:`Ctrl+K` and
`links <https://nuvus.de>`_. Lists keep their markers quiet:

* A first point
* A second point with a nested list

  1. One
  2. Two

* A third point

Admonitions
-----------

.. note:: A note uses the primary colour.

.. tip:: A tip uses the success colour.

.. warning:: A warning uses the warning colour.

.. important:: An important note uses the primary colour.

.. seealso:: The `sphinx-needs documentation <https://sphinx-needs.readthedocs.io>`_.

Code
----

.. code-block:: python
   :linenos:
   :emphasize-lines: 4

   from dataclasses import dataclass

   @dataclass
   class Requirement:
       """A single requirement."""
       id: str
       title: str
       priority: int = 2

       def is_critical(self) -> bool:
           return self.priority <= 1  # 1 is the highest

.. code-block:: console

   $ sphinx-build -b html docs docs/_build/html
   build succeeded.

Tables
------

.. list-table:: Supply limits
   :header-rows: 1

   * - Parameter
     - Min
     - Typ
     - Max
   * - Supply voltage
     - 9 V
     - 13.5 V
     - 16 V
   * - Current
     - --
     - 120 mA
     - 400 mA

Definition lists
----------------

Requirement
   A statement of what the system shall do.

Specification
   A statement of how the system does it.

Block quote
-----------

   Make it as simple as possible, but not simpler.
