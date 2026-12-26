Project brief
=============

This is Project 7 of the Autoware MSc projects, *Operational Design Domain (ODD)
Departure Check*, split into numbered items. A requirement names the items it comes from
in ``:derives:``, so an item that no requirement covers is visible in
:doc:`/traceability`.

The items restate the assignment and are fixed. To disagree with one, raise an issue.

Goal
----

.. brief:: Decide and predict
   :id: PB-GOAL-01

   Build a runtime function that decides whether the vehicle is inside its ODD and, more
   importantly, predicts early enough that it is about to leave it, so that a handover, a
   speed reduction or a minimum risk manoeuvre can start in time.

.. brief:: Research question
   :id: PB-RQ-01

   How early and how reliably can an ODD departure be predicted from information available
   on board, and what does earlier warning cost in false alarms?

What we receive
---------------

- The ODD of the vehicle, in the style of the OpenODD format:
  :doc:`/requirements/inputs/index`.
- A Lanelet2 map of the environment and two routes on it: :doc:`test_environment`.

What we create ourselves
------------------------

.. brief:: Reference labels
   :id: PB-OWN-01

   There is no answer key. We build our own reference of when the vehicle is inside and
   outside the ODD. It is derived independently of the monitor, the monitor never sees it,
   and we document how it was built and checked for mistakes.

.. brief:: Condition data
   :id: PB-OWN-02

   The simulator does not provide every condition of the ODD, for example visibility, road
   surface or sensor performance. We inject them: a value scripted over time, degraded
   sensor data or an overridden signal. Each injection is described, with the reason why it
   is realistic. The monitor sees only what a real vehicle would see, never the injected
   truth.

Guardrails
----------

.. brief:: The ODD is an input
   :id: PB-GRD-01

   We do not change the ODD. If a part of it cannot be monitored on board, we document the
   gap.

.. brief:: Only on-board information
   :id: PB-GRD-02

   Only conditions the vehicle can observe or derive on board are monitored. For each one
   we state where its value comes from, how uncertain it is and how late it arrives.

.. brief:: Supervise, do not control
   :id: PB-GRD-03

   The function only supervises and signals. It does not control the vehicle.

.. brief:: Four answers
   :id: PB-GRD-04

   The function tells *inside*, *departure expected*, *outside* and *cannot be determined*
   apart. Missing or doubtful information is reported, not hidden.

.. brief:: Documented signal
   :id: PB-GRD-05

   The signal and its meaning are documented so that another module, for example one that
   triggers a minimum risk manoeuvre, can use it without knowing the internals.

Implementation
--------------

.. brief:: ODD mapping
   :id: PB-IMP-01

   Translate each ODD attribute into a measurable condition. Decide which ones can be
   observed directly, which can only be estimated and which cannot be monitored on board,
   and document the mapping with its reasons.

.. brief:: Estimators
   :id: PB-IMP-02

   At least one attribute is not available as a ready signal in the Autoware pipeline and
   is estimated from sensor or system data. Evaluate how good the estimate is.

.. brief:: Monitor design
   :id: PB-IMP-03

   Design how attributes are combined, how a prediction over a time or distance horizon is
   made from route, map and trends, and how flickering is avoided. Justify the horizon.

.. brief:: Probability of departure
   :id: PB-IMP-04

   Go beyond a yes-or-no flag: estimate the probability or confidence that the vehicle
   leaves the ODD within the horizon, and check whether the estimate is calibrated.

.. brief:: Fixed-limit baseline
   :id: PB-IMP-05

   Compare with a baseline that only checks the current values against fixed limits.

.. brief:: Fault injection
   :id: PB-IMP-06

   Inject faults into the measured attributes and find out where the monitor stops being
   reliable.

.. brief:: ROS 2 integration
   :id: PB-IMP-07

   Integrate the monitor as a ROS 2 component and measure its computation cost.

Theory to study: triggering conditions, runtime monitoring, state estimation of conditions
that are not measured directly, uncertainty propagation, time-to-event and change-point
detection, probabilistic forecasting and calibration, detection theory, and state machines
with hysteresis.

Testing
-------

.. brief:: Scenarios with a known departure
   :id: PB-TST-01

   Scripted scenarios in which the departure is known by construction: leaving the mapped or
   permitted area, speed or road-type limits, degraded visibility or sensor performance,
   degraded localization.

.. brief:: Gradual and sudden departures
   :id: PB-TST-02

   Both kinds are tested.

.. brief:: Near misses and no departure
   :id: PB-TST-03

   Cases that come close to a limit without crossing it, and scenarios without any
   departure.

.. brief:: Faults and repeated runs
   :id: PB-TST-04

   Injected measurement faults, and repeated runs.

Evaluation metrics
------------------

All of them are reported.

.. brief:: Detection rate
   :id: PB-MET-01

   Share of real departures that were detected.

.. brief:: Warning lead time
   :id: PB-MET-02

   Time between the warning and the departure.

.. brief:: False alarms against missed departures
   :id: PB-MET-03

   False-alarm rate and missed-departure rate, as a trade-off curve.

.. brief:: Calibration
   :id: PB-MET-04

   How well the departure probability matches what happens.

.. brief:: Quality of the estimated attributes
   :id: PB-MET-05

   Error of each estimator against the reference.

.. brief:: Share of undetermined time
   :id: PB-MET-06

   Share of time in *cannot be determined*.

.. brief:: State changes per kilometre
   :id: PB-MET-07

   How often the reported state changes.

.. brief:: Robustness
   :id: PB-MET-08

   How the metrics change under injected faults.

.. brief:: Computation cost
   :id: PB-MET-09

   What the monitor costs to run.

Expected result
---------------

.. brief:: Reusable monitor
   :id: PB-EXP-01

   A reusable ODD monitor for Autoware with a documented interface and a documented mapping
   from the given ODD to monitored conditions.

.. brief:: Quantitative comparison
   :id: PB-EXP-02

   A quantitative comparison with the fixed-limit baseline, including the fault-injection
   study.

.. brief:: Reproducible scenarios
   :id: PB-EXP-03

   Test scenarios that somebody else can run again.

.. brief:: Answer to the research question
   :id: PB-EXP-04

   A clear answer to the research question.
