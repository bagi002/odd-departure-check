Provided inputs
===============

The files we received with the assignment, in ``docs/requirements/inputs``. **They are not
changed** (:need:`PB-GRD-01`). The static checks compare them with ``SHA256SUMS``.

.. list-table::
   :header-rows: 1
   :widths: 34 66

   * - File
     - Content
   * - ``odd.json``
     - The ODD: 4 static conditions from the map (``H-01`` to ``H-04``), 6 of the environment
       (``E``), 9 of traffic (``T``) and 2 of the vehicle (``S``).
   * - ``odd_region_and_routes.json``
     - The geofence and Route A and Route B: lanelet IDs, start and goal pose, length.
   * - ``region_lanelets.csv``
     - 322 road lanelets that touch the region: speed limit, location, turn direction, traffic
       light, length, midpoint, and whether they cross the geofence.
   * - ``odd_region_routes.png``
     - Overview picture.

The lanelet data comes from the Nishi-Shinjuku Autoware map, licensed
`CC BY-NC 4.0 <https://creativecommons.org/licenses/by-nc/4.0/>`__, and is used for coursework only.

The conditions of the ODD
-------------------------

The vehicle is inside the ODD only if **all** 21 conditions hold.

.. list-table::
   :header-rows: 1
   :widths: 12 28 60

   * - ID
     - Attribute
     - Inside the ODD
   * - ``H-01``
     - Geofence
     - The rear axle centre is inside the polygon
   * - ``H-02``
     - Road location
     - ``urban``, not ``private``
   * - ``H-03``
     - Speed limit of the lanelet
     - At most 50 km/h
   * - ``H-04``
     - Lanelet subtype
     - ``road``, not ``road_shoulder`` or ``walkway``
   * - ``E-01``
     - Time of day
     - Sun at least 15° above the horizon
   * - ``E-02``
     - Sun glare
     - Not with the sun below 25° and less than 20° from the heading
   * - ``E-03``
     - Rain
     - At most 2.5 mm/h
   * - ``E-04``
     - Other precipitation
     - No snow, hail or sleet
   * - ``E-05``
     - Visibility
     - At least 200 m, no fog or dense smoke
   * - ``E-06``
     - Road surface
     - Dry or damp, no standing water, ice or snow
   * - ``T-01``
     - Pedestrians
     - At most 3 within 30 m
   * - ``T-02``
     - Pedestrians on the carriageway
     - None outside a crosswalk within 30 m
   * - ``T-03``
     - Cyclists
     - None within 50 m
   * - ``T-04``
     - E-scooters, wheelchairs, skateboards
     - None within 50 m
   * - ``T-05``
     - Vehicle density
     - At most 6 other vehicles within 50 m
   * - ``T-06``
     - Emergency vehicles
     - None with active lights or siren within 50 m
   * - ``T-07``
     - Roadworks
     - None on the route within 100 m
   * - ``T-08``
     - Obstacles on the carriageway
     - None on the route within 100 m
   * - ``T-09``
     - Traffic signals
     - Operational, not dark, flashing or conflicting
   * - ``S-01``
     - Ego speed
     - At most 50 km/h
   * - ``S-02``
     - Camera occlusion
     - At most 10 % of the image

``odd.json`` is the reference if this table and the file disagree.
