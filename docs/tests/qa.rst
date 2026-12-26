QA tests
========

The requirements on the whole function, in scenarios on Route A and Route B with recorded results. IDs: ``TC-QA-001``.

The brief asks for known departures, gradual and sudden ones, near misses, runs without a departure, and injected faults (:need:`PB-TST-01` to :need:`PB-TST-04`).

.. needtable::
   :filter: type == "tc" and id.startswith("TC-QA")
   :columns: id, title, verifies as "Verifies", execution, status
   :style: table
   :filter_warning: None written yet.
