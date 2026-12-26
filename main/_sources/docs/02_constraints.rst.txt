2. Constraints
==============

From the assignment
-------------------

- The ODD is given and not changed (:need:`PB-GRD-01`).
- Only information available on board is used (:need:`PB-GRD-02`).
- The function supervises and does not control (:need:`PB-GRD-03`).
- Reference labels are independent of the monitor and hidden from it (:need:`PB-OWN-01`).
- Tests run in the geofenced area on Route A and Route B, on the provided map
  (:doc:`process/test_environment`).

Technical
---------

- ROS 2 and Autoware, reusing existing packages and message types.
- C++ or Python, whatever suits the task and Autoware.
- Simulation only: planning simulator, AWSIM or rosbag replay. The design should not prevent
  later use on the PIXKIT vehicle.
- Thresholds and topic names are ROS 2 parameters.

.. admonition:: To be decided

   The Autoware version and the ROS 2 distribution. The assignment does not name them. The
   pipelines use Humble until the team decides (``ROS_DISTRO`` in
   ``infrastructure/ci/common.sh``). Record the decision as an ADR.

Organisational
--------------

- Eight weeks, six deliverables, three milestones
  (:doc:`process/development_process`).
- A team of four. Everybody's contribution is visible in the git history.
- The map is licensed CC BY-NC 4.0 and used for coursework only.
