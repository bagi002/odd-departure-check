7. Deployment view
==================

.. admonition:: To be written

   - Where the monitor runs next to Autoware, and what it needs.
   - The verification setup: simulator, scenarios, recorded topics, tools that compute the
     metrics.

What the pipelines can run
--------------------------

GitHub's runners have no GPU, so AWSIM does not run there. Tests that need the full simulator
run on a team machine and commit their JUnit result as evidence, see :doc:`/tests/index`.
