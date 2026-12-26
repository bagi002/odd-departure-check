11. Risks and technical debt
============================

Known from the provided material. Extend it as the project goes on.

.. list-table::
   :header-rows: 1
   :widths: 34 33 33

   * - Risk
     - Effect
     - What we do
   * - The assignment names no Autoware version.
     - Topics and messages differ between versions.
     - Decide early, record it as an ADR, name the version with every result.
   * - Route B leaves the ODD on a rule that is easy to miss: after the right turn, lanelet 143
       has a limit of 60 km/h (``H-03`` allows 50) before the geofence ends.
     - Reference labels that only look at the geofence put the departure too late.
     - Derive the labels from all static rules, and check them by hand on this spot.
   * - ``region_lanelets.csv`` does not contain lanelet 148, the last one of Route B, because
       it is outside the region.
     - A lookup in the file finds nothing.
     - Read the map itself, or treat the lanelet as outside.
   * - Conditions such as visibility and road surface have to be injected.
     - The monitor could see the truth by accident.
     - Keep injection and monitor in separate packages with separate topics.
   * - The full simulator does not run in the pipelines.
     - System tests are run by hand and may be outdated.
     - Commit the result with the commit it was measured on.
