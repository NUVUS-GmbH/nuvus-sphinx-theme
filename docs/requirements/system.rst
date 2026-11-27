System requirements
===================

Power
-----

.. req:: Operate from a 12 V vehicle supply
   :id: REQ_SYS_001
   :status: accepted
   :tags: power
   :priority: high

   The controller **shall** operate from 9 V to 16 V without reset.

.. req:: Survive load dump
   :id: REQ_SYS_002
   :status: open
   :tags: power; emc
   :priority: high
   :links: REQ_SYS_001

   The controller **shall** survive a load dump pulse according to ISO 16750-2.

Communication
-------------

.. req:: CAN FD interface
   :id: REQ_SYS_003
   :status: accepted
   :tags: can
   :priority: medium

   The controller **shall** communicate over one CAN FD channel at 2 Mbit/s.
