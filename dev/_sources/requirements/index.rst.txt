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
2. The ``/write-requirements`` skill compares the four views and opens a pull request with the
   requirements. They link back to the use cases and to the
   :doc:`brief </docs/process/project_brief>`, and large ones are split into parts.
3. A comment on that pull request lists where we disagree: who, with whom and about what. The
   disputed part of a requirement stays ``TBD`` until we decide there.
4. A review turns ``draft`` into ``approved``.

The rules are in :doc:`/docs/process/writing_requirements`, and the ``/write-requirements``
skill follows them.

Where each part of D1 is
------------------------

.. list-table::
   :header-rows: 1

   * - Required content
     - Page
   * - Purpose and scope
     - This page
   * - Context and assumptions
     - :doc:`/docs/03_context_and_scope`, :doc:`assumptions_and_open_questions`
   * - Definitions and abbreviations
     - :doc:`/docs/12_glossary`
   * - Requirements with source and justification
     - The pages of the seven categories, from :doc:`functional` to :doc:`reproducibility`
   * - Baselines and metrics
     - :doc:`baselines_and_metrics`
   * - Literature review, research question and hypothesis
     - :doc:`research`
   * - Open questions and risks
     - :doc:`assumptions_and_open_questions`, :doc:`/docs/11_risks_and_technical_debt`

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
