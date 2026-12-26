Architecture
============

The architecture follows the twelve chapters of `arc42 <https://arc42.org>`__. Together they
are deliverable D2.

.. toctree::
   :maxdepth: 1

   01_introduction_and_goals
   02_constraints
   03_context_and_scope
   04_solution_strategy
   05_building_block_view
   06_runtime_view
   07_deployment_view
   08_crosscutting_concepts
   09_architecture_decisions
   10_quality_requirements
   11_risks_and_technical_debt
   12_glossary

Where each part of D2 is
------------------------

.. list-table::
   :header-rows: 1

   * - Required content
     - Chapter
   * - Overview and design goals
     - :doc:`01_introduction_and_goals`, :doc:`04_solution_strategy`
   * - Context diagram
     - :doc:`03_context_and_scope`
   * - Module decomposition, internal diagram, interface and parameter tables
     - :doc:`05_building_block_view`
   * - Behaviour: states, algorithm, timing
     - :doc:`06_runtime_view`
   * - Verification setup
     - :doc:`07_deployment_view`
   * - Trade study and decision records
     - :doc:`09_architecture_decisions`
   * - Requirement-to-design traceability
     - :doc:`/traceability`, generated

Architecture elements
---------------------

Modules, interfaces and other parts that realise a requirement are written as ``arch``
elements, so that they can be linked and tested.

.. list-table::
   :header-rows: 1

   * - ID
     - Kind
     - Chapter
   * - ``ARC-BLK-001``
     - Building block
     - 5
   * - ``ARC-INT-001``
     - Interface
     - 5
   * - ``ARC-RUN-001``
     - Runtime behaviour
     - 6
   * - ``ARC-DEP-001``
     - Deployment
     - 7
   * - ``ARC-CON-001``
     - Crosscutting concept
     - 8
   * - ``ADR-001``
     - Decision
     - 9
