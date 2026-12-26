Baselines and metrics
=====================

Baselines
---------

At least two are required.

.. list-table::
   :header-rows: 1

   * - Baseline
     - What it is
   * - Unmodified Autoware
     - The system without the monitor.
   * - Fixed limits
     - A monitor that only checks the current values against the limits of the ODD, without
       prediction (:need:`PB-IMP-05`).

Metrics
-------

All of them are reported. The brief names them, the exact definitions are ours.

.. admonition:: To be written

   The definition of each metric: formula, unit, what counts as one event, and the requirement
   that uses it. Define them before the first evaluation run.

.. needtable::
   :filter: type == "brief" and id.startswith("PB-MET")
   :columns: id, title, content as "What the brief asks for", derives_back as "Requirements"
   :colwidths: 14, 24, 42, 20
   :style: table
   :filter_warning: None written yet.
