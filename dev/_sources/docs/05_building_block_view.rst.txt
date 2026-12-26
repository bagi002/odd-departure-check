5. Building block view
======================

.. admonition:: To be written

   - A diagram of the modules inside the monitor and the data between them. Typical blocks are
     input validation, estimators, the core decision, the state machine, output, parameters
     and diagnostics.
   - One ``arch`` element (``ARC-BLK``) for each module, linked to its requirements.
   - One ``arch`` element (``ARC-INT``) for each interface.

ODD mapping
-----------

.. admonition:: To be written

   One row for each of the 21 conditions of ``odd.json`` (:need:`PB-IMP-01`): observed,
   estimated or not monitored, where the value comes from, how uncertain it is, how late it
   arrives, and why.

Interfaces
----------

.. admonition:: To be written

   Table: name, message type, direction, rate, QoS, frame, units. Prefer Autoware message
   types.

Parameters
----------

.. admonition:: To be written

   Table: name, default, unit, valid range, meaning.
