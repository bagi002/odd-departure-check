Development process
===================

The project runs for 8 weeks and follows a simplified V-model. The left side specifies, the
right side verifies the same level.

.. list-table::
   :header-rows: 1

   * - Level
     - Specification
     - Verification
   * - System
     - :doc:`Requirements </requirements/index>`
     - :doc:`QA tests </tests/qa>` in simulation
   * - Component
     - :doc:`Architecture </docs/index>`
     - :doc:`Integration tests </tests/integration>` inside Autoware
   * - Unit
     - Code in ``src/``
     - :doc:`Unit tests </tests/unit>`

**The key rule:** every requirement has at least one test, and every test points to at least
one requirement. The pipelines calculate this every night, see :doc:`/traceability`.

Stages and deliverables
-----------------------

.. list-table::
   :header-rows: 1
   :widths: 10 24 26 40

   * - Weeks
     - Stage
     - Deliverable
     - Where it lives here
   * - 1–2
     - Requirements and research
     - D1 Requirements Specification
     - :doc:`/requirements/index`
   * - 2–3
     - Architecture
     - D2 Architecture and Design Document
     - :doc:`/docs/index`
   * - 3–6
     - Implementation
     - D3 Code, README, implementation notes
     - ``src/``, ``README.md``, notes in ``src/README.md``
   * - 5–7
     - Testing in simulation
     - D4 Experiment Protocol, Test Plan and Test Report
     - :doc:`/tests/index`
   * - 7–8
     - Report and defense
     - D5 Final Report, D6 Presentation
     - Built from D1 to D4

Stages overlap, but the documents stay consistent: a change of the design changes the
documents in the same pull request. What is handed in describes what was built.

Typical lengths: D1 8 to 12 pages, D2 6 to 10, implementation notes 1 to 3, D5 20 to 30. The
notes say what was built compared with the plan, what deviates from D1 and D2 and why, and what
is open. The defense is usually 15 minutes with 10 to 15 slides, and 10 minutes of questions.

The version handed in at a milestone must stay available. Make a release for each
milestone, its tag is that version.

Milestone checklists
--------------------

Milestone 1: requirements (week 2)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- Every item of the :doc:`project_brief` is covered by a requirement.
- Every requirement has an ID, a measurable criterion, a verification method and a source.
- Every number has a justification.
- At least two baselines and all metrics are defined.
- The literature review (6 to 10 sources), the hypothesis and the assumptions are written.

Milestone 2: architecture (week 3)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- The context diagram and the internal diagram exist and agree with each other.
- All interfaces and parameters are in tables.
- Every requirement is realised by an architecture element.
- A trade study compares at least two designs, and the decisions are recorded.
- The verification setup is described.

Mid-project check (about week 4)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- The unmodified Autoware baseline runs and is measured.
- A walking skeleton moves data from input to output inside Autoware.
- The README and the first unit tests exist.

Milestone 3: test results (week 7)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- Every planned test case was executed, or its omission is explained.
- Scripts in this repository compute the metrics.
- The requirement coverage table is complete.
- Raw data is stored and referenced.

Final submission (week 8)
~~~~~~~~~~~~~~~~~~~~~~~~~

- D1 to D6 are complete and agree with each other.
- Somebody else can build and run the work with the README alone.
- The presentation and the demo fit the time limit, with a fallback for the demo.

How we build
------------

- Reproduce the baseline first. Record the unmodified Autoware before changing anything.
- Start with a walking skeleton, integrate early, then add functions one at a time.
- Reuse Autoware packages and message types, and extend rather than rewrite.
- Thresholds, topic names and tunable values are ROS 2 parameters in YAML files.
- Validate inputs, handle missing and stale data, never crash on an invalid message.
- One launch command starts the component, one starts an experiment. Random seeds are fixed.
- No large binaries in git. Link recordings, maps and models.
- Name and reference every external library, model and dataset.

How we experiment
-----------------

- The experiment protocol is committed **before the first evaluation run**: hypotheses,
  scenarios, metric definitions, number of runs, seeds, pass criteria and analysis method.
  Every later deviation is written down.
- Compare with at least two baselines: the unmodified Autoware, and the monitor that checks
  current values against fixed limits (:need:`PB-IMP-05`).
- Baseline and monitor run with the same scenarios, maps, parameters and seeds.
- Repeat every condition at least 10 times, and use at least 3 training seeds for a learned
  model. Report mean, standard deviation and the 95 % confidence interval.
- Say that one method is better only with a statistical test or intervals that do not
  overlap.
- Run ablations (replace one part at a time) and a sensitivity analysis of the main
  parameters.
- Split training, tuning and test data by scenario or route, never by frame.
- Record the commit, parameters, scenario and seed of every run.
- Report failures and negative results. An analysed failure is a result.

How it is graded
----------------

.. list-table::
   :header-rows: 1

   * - Criterion
     - Suggested weight
   * - Requirements and architecture
     - 20 %
   * - Implementation
     - 25 %
   * - Testing and results
     - 25 %
   * - Final report
     - 15 %
   * - Defense and presentation
     - 15 %

Each member's contribution must be visible in the git history and in the report. In the
defense everybody answers questions about their own part.
