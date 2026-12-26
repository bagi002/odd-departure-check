Requirements
============

Together these pages are deliverable D1, the Requirements Specification.

Purpose and scope
-----------------

The monitor decides whether the vehicle is inside its ODD and predicts that it is about to
leave it (:need:`PB-GOAL-01`).

**In scope:** the ODD given in ``odd.json``, monitoring of its conditions with on-board
information, prediction with a probability, a documented signal, comparison with baselines, a
fault-injection study, in simulation on Route A and Route B.

**Out of scope:** changing the ODD, controlling the vehicle, tests on the physical vehicle.

From views to requirements
--------------------------

1. Each of us writes a view of the project with use cases: :doc:`visions/index`.
2. We merge the four views, discuss what contradicts, and write requirements that link back to
   the use cases and to the :doc:`brief </docs/process/project_brief>`.
3. Large requirements are split into parts.
4. A review turns ``draft`` into ``approved``.

The rules are in :doc:`/docs/process/writing_requirements`, and the ``/write-requirements``
skill follows them.

Overview
--------

.. needtable::
   :types: req
   :columns: id, title, priority, verification, status
   :style: table
   :filter_warning: None written yet.

.. toctree::
   :hidden:

   visions/index
   functional
   interface
   performance
   configurability
   robustness
   logging
   reproducibility
   baselines_and_metrics
   research
   assumptions_and_open_questions
   inputs/index
