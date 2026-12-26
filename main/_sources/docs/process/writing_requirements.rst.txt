Writing requirements
====================

The brief is a wish list. A requirement turns one wish into a statement that anybody can
later judge true or false. "The component should react quickly" is a wish. "The component
shall publish its result within 100 ms after receiving the input" is a requirement.

Finding requirements
--------------------

1. Read the :doc:`project_brief` line by line. Each action word (detect, measure, compare,
   log) hides at least one requirement.
2. Run the part of Autoware we touch and watch it. Which topics flow, at what rate? That
   gives the interfaces and the baseline.
3. Ask who uses the result and when. These are the use cases in
   :doc:`/requirements/visions/index`.
4. Ask what could go wrong: missing, late, invalid or extreme input.
5. Ask how we will know that it works. The answers are metrics and acceptance criteria.

Categories
----------

The category is part of the ID, and each category has its own page.

.. list-table::
   :header-rows: 1

   * - ID
     - Category
     - Question it answers
   * - ``REQ-FUN-001``
     - :doc:`Functional </requirements/functional>`
     - What must it do?
   * - ``REQ-INT-001``
     - :doc:`Interface </requirements/interface>`
     - What does it read and publish?
   * - ``REQ-PRF-001``
     - :doc:`Performance </requirements/performance>`
     - How fast, how accurate, how much load?
   * - ``REQ-CFG-001``
     - :doc:`Configurability </requirements/configurability>`
     - What can be adjusted without recompiling?
   * - ``REQ-ROB-001``
     - :doc:`Robustness </requirements/robustness>`
     - What happens when input is missing, late or invalid?
   * - ``REQ-LOG-001``
     - :doc:`Logging </requirements/logging>`
     - What is recorded to analyse a run?
   * - ``REQ-REP-001``
     - :doc:`Reproducibility </requirements/reproducibility>`
     - How does somebody else run our work?

Rules
-----

.. list-table::
   :header-rows: 1
   :widths: 30 32 38

   * - Rule
     - Bad
     - Good
   * - "Shall" for *must*, "should" for *should* and *could*
     - It would be nice if it logged.
     - The node shall log every decision.
   * - One statement only
     - It shall detect errors, log them and stop the car.
     - Three requirements.
   * - Measurable, no vague words such as fast, good, robust
     - Reacts quickly.
     - Reacts within 100 ms.
   * - Says what, not how
     - Use a KD-tree for the search.
     - The search shall return the nearest lane within 50 ms.
   * - A named test can decide it
     - The code shall be good.
     - All unit tests pass.

How it looks
------------

The example is fictional: a component that checks goal poses.

.. code-block:: rst

   .. req:: Publish the result in time
      :id: REQ-PRF-001
      :status: draft
      :priority: must
      :verification: measurement
      :acceptance: The 95th percentile of the latency over 50 goals is at most 100 ms.
      :justification: Route planning starts 200 ms after a goal, measured on the baseline.
      :source: Baseline measurement, see baselines_and_metrics
      :derives: PB-GOAL-01, UC-BLA-002

      The validator **shall** publish the result within 100 ms after it receives the goal.

.. list-table::
   :header-rows: 1
   :widths: 22 78

   * - Field
     - Content
   * - ``status``
     - ``draft`` until the team agreed on it in a review, then ``approved``.
   * - ``priority``
     - ``must``: incomplete without it. ``should``: expected unless a reason is documented.
       ``could``: bonus.
   * - ``verification``
     - ``test``, ``measurement`` or ``inspection``.
   * - ``acceptance``
     - The threshold that decides pass or fail.
   * - ``source``
     - Brief item, ODD attribute (``H-03``), physical limit, paper or measurement.
   * - ``justification``
     - Why the number is what it is. Required as soon as the acceptance contains a number.
   * - ``derives``
     - IDs of the brief items and use cases it comes from.
   * - ``refines``
     - ID of the larger requirement it is a part of.

The build fails if a field is missing, a value is not allowed or a link leads nowhere.

Splitting a requirement
-----------------------

A requirement that holds several statements stays as the parent and is split. The parts
point to it with ``:refines:``.

.. code-block:: rst

   .. req:: Classify every goal
      :id: REQ-FUN-001
      ...

   .. req:: Reject a goal outside every lane
      :id: REQ-FUN-002
      :refines: REQ-FUN-001
      ...

   .. req:: Reject a goal with a wrong heading
      :id: REQ-FUN-003
      :refines: REQ-FUN-001
      ...

Architecture and tests link to the parts. The parent counts as covered when **all** its
parts are, and as passing when all their tests pass. The parts together must say everything
the parent says.

Common mistakes
---------------

- Describing the solution instead of the need.
- Only the happy path. Missing, late and invalid data need requirements too.
- Copying the brief. Each sentence becomes a measurable statement.
- Too many or too few. Aim for 15 to 30, each one meaningful.
- Numbers without a reason. They are not accepted.

Checklist
---------

- Every brief item and every use case is covered.
- Every category was considered.
- Baselines and metrics are defined.
- Open questions and risks are listed.
- Somebody else can read each requirement and say how it would be tested.
