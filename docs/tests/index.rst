Tests
=====

Every requirement and every architecture element has its own test case, and every test case
points to at least one of them. Together with the
:doc:`experiment_protocol` and the :doc:`test_report`, these pages are deliverable D4.

.. list-table::
   :header-rows: 1

   * - Level
     - ID
     - Checks
     - Code
   * - :doc:`unit`
     - ``TC-UNIT-001``
     - One function or module, without ROS
     - ``src/<package>/test/unit``
   * - :doc:`integration`
     - ``TC-INT-001``
     - Interfaces and message flow between nodes
     - ``src/<package>/test/integration``
   * - :doc:`qa`
     - ``TC-QA-001``
     - Requirements on the whole function, in scenarios
     - ``src/<package>/test/qa``

.. toctree::
   :hidden:

   unit
   integration
   qa
   experiment_protocol
   test_report

How a test case looks
---------------------

One test case is one scenario and checks one behaviour. The example is fictional.

.. code-block:: rst

   .. tc:: A goal beside the lane is rejected
      :id: TC-UNIT-001
      :verifies: REQ-FUN-002, ARC-BLK-001
      :execution: ci
      :pass_criterion: The result is REJECTED with reason OFF_LANE.

      | **GIVEN** a map with one straight lane
      | **WHEN** a goal 5 m beside the lane is checked
      | **THEN** the result is REJECTED with reason OFF_LANE

The code carries the ID in its name. This is how a result finds its test case:

.. code-block:: python

   def test_tc_unit_001_given_goal_beside_lane_when_checked_then_rejected_off_lane():
       # GIVEN
       ...
       # WHEN
       ...
       # THEN
       assert ...

A test case may have several runs, such as parameters or repetitions. It passes only if all of
them pass.

The full rules are in the ``/write-test-cases`` skill.

Tests the pipelines cannot run
------------------------------

Tests with the full simulator, measurements and inspections happen on a team machine. Their
test case has ``:execution: evidence``, and the result is a JUnit XML file in
``docs/tests/evidence``, with the same naming rule. The pull request that adds the file names
the commit, scenario, route and seeds, and where the raw data is.

All test cases
--------------

.. needtable::
   :types: tc
   :columns: id, title, verifies as "Verifies", execution, status
   :style: table
   :filter_warning: None written yet.
