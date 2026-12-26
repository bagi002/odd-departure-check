1. Introduction and goals
=========================

The monitor runs beside Autoware and answers one question all the time: is the vehicle inside
its ODD, and will it stay there? See :need:`PB-GOAL-01`.

Essential features
------------------

- Reports one of four states: *inside*, *departure expected*, *outside*, *cannot be
  determined* (:need:`PB-GRD-04`).
- Estimates the probability of leaving the ODD within a horizon (:need:`PB-IMP-04`).
- Covers static conditions from the map and dynamic conditions of environment, traffic and
  vehicle, as described in ``odd.json``.
- Signals only. It never controls the vehicle (:need:`PB-GRD-03`).

Quality goals
-------------

The order is a proposal for the team to confirm with the requirements.

.. list-table::
   :header-rows: 1

   * - Goal
     - Why it matters
   * - Early and reliable warning
     - It is the research question: lead time against false alarms.
   * - Honesty about uncertainty
     - Missing information is reported as *cannot be determined*, never as *inside*.
   * - Usable by others
     - Another module can react to the signal without knowing the internals.
   * - Reproducible results
     - Somebody else reruns an experiment and gets the same numbers.

Stakeholders
------------

.. list-table::
   :header-rows: 1

   * - Who
     - What they need
   * - Lecturer and evaluation committee
     - Evidence for every claim, traceable from requirement to test
   * - Future students
     - Documentation to rebuild and extend the monitor
   * - PIXKIT vehicle team
     - A component they can later run on the vehicle
   * - Safety engineer
     - A documented signal with a known false-alarm and miss rate

More may follow from the :doc:`use cases </requirements/visions/index>`.
