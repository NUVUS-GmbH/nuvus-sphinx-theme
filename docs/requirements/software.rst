Software requirements
=====================

.. spec:: Supply monitor
   :id: SPEC_SW_001
   :status: in progress
   :links: REQ_SYS_001; REQ_SYS_002
   :tags: power

   The supply monitor samples ``VBAT`` every 1 ms and raises ``UNDERVOLTAGE`` below 9 V.

.. impl:: Supply monitor driver
   :id: IMPL_SW_001
   :status: done
   :links: SPEC_SW_001

   Implemented in ``src/power/supply_monitor.c``.

.. test:: Supply monitor thresholds
   :id: TEST_SW_001
   :status: passed
   :links: SPEC_SW_001

   Sweep ``VBAT`` from 8 V to 17 V and check the flag edges.

Traceability
------------

.. needflow::
   :filter: "power" in tags or type in ["impl", "test"] and "SW" in id

.. needtable::
   :filter: "SW" in id or "SYS" in id
   :columns: id;title;type;status;incoming;outgoing
   :style: table
