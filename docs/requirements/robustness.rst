Robustness requirements
=======================

What happens when input is missing, late, invalid or extreme. IDs: ``REQ-ROB-001``.

Think of an input that stops, NaN values, a lost localization, and when the answer becomes *cannot be determined* (:need:`PB-GRD-04`).

.. needtable::
   :filter: type == "req" and id.startswith("REQ-ROB")
   :columns: id, title, priority, verification, status
   :style: table
   :filter_warning: None written yet.
