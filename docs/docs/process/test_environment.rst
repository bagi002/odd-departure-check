Test environment
================

All measurements, experiments and test runs happen in the area below, on Route A and
Route B, on the provided map. An extra scenario or environment must include this area and
both routes, so that results stay comparable. Every reported result names its route, map
and poses.

The provided files are in :doc:`/requirements/inputs/index`.

.. image:: /requirements/inputs/odd_region_routes.png
   :alt: Map of the region with the rectangular geofence, Route A in orange and Route B in purple
   :width: 100%

Map
---

The unmodified Nishi-Shinjuku Autoware map (``lanelet2_map.osm`` and
``pointcloud_map.pcd``). Coordinates are in the map frame, which equals the ``local_x`` and
``local_y`` tags of the Lanelet2 nodes (MGRS grid 54SUE).

The map is licensed CC BY-NC 4.0: keep its licence file with it and use it for coursework
only. It is too large for this repository, so everyone keeps a local copy.

Geofence
--------

A rectangle of 500 m x 320 m. RViz does not draw it.

.. list-table::
   :header-rows: 1

   * - Corner
     - x [m]
     - y [m]
   * - South-west
     - 81490
     - 50170
   * - South-east
     - 81990
     - 50170
   * - North-east
     - 81990
     - 50490
   * - North-west
     - 81490
     - 50490

To see it in RViz, open the Views panel (Orbit view) and set the focal point to X = 81740,
Y = 50330, Z = 0 and the distance to 700. RViz starts near the origin and does not jump to a
published pose. To read the coordinates of a point, use the Publish Point tool and run
``ros2 topic echo /clicked_point``.

Some lanelets cross the boundary (``straddles_boundary`` in ``region_lanelets.csv``). We
decide and document how they are treated.

Routes
------

.. list-table::
   :header-rows: 1

   * - Pose
     - x
     - y
     - orientation z
     - orientation w
   * - Route A start
     - 81511.04
     - 50191.40
     - 0.0913
     - 0.9958
   * - Route A goal
     - 81912.64
     - 50262.67
     - 0.0935
     - 0.9956
   * - Route B start
     - 81886.03
     - 50447.67
     - -0.9956
     - 0.0940
   * - Route B goal
     - 81506.87
     - 50543.70
     - 0.7649
     - 0.6441

Route A is about 408 m long with 2 signalised lanelets, Route B about 513 m with 3. The
ground is at about z = 34 m; correct it if a pose does not land on the road.

Set the start pose, here for Route A:

.. code-block:: bash

   ros2 topic pub --once /initialpose geometry_msgs/msg/PoseWithCovarianceStamped \
     "{header: {frame_id: map}, pose: {pose: {position: {x: 81511.04, y: 50191.40, z: 34.0}, orientation: {z: 0.0913, w: 0.9958}}}}"

Then the goal:

.. code-block:: bash

   ros2 topic pub --once /planning/mission_planning/goal geometry_msgs/msg/PoseStamped \
     "{header: {frame_id: map}, pose: {position: {x: 81912.64, y: 50262.67, z: 34.0}, orientation: {z: 0.0935, w: 0.9956}}}"

The topic names are the usual ones. Check yours with
``ros2 topic list | grep -E "initialpose|goal"``.

Check the planned route with ``ros2 topic echo --once /planning/routing/route``. Its lanelet
IDs should match ``lanelet_ids`` in ``odd_region_and_routes.json``. If they do not, tell the
lecturer.

What the map does not contain
-----------------------------

Time of day, weather and traffic. We create them ourselves, see :need:`PB-OWN-02`.
