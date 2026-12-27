Four views of the project
=========================

Before we write requirements, each of us writes down how they see the project and which use
cases they expect. The views are written independently: where they agree we have the core of
the project, and they may complete each other: not everybody has to mention everything. Only
where two views contradict do we have something to decide.

.. toctree::
   :maxdepth: 1

   blagoje
   luka
   marijana
   petar

How to write yours
------------------

- Fill in your page and open a pull request to ``dev`` that closes your issue.
- Write it before you read the others, and in your own words. An AI may correct your English,
  but the ideas should be yours. Four copies of one AI answer tell us nothing.
- Write at least five use cases, and make at least two of them about something going wrong.
- Do not worry about "shall" and exact numbers. That is the next step.

A use case looks like this. The example is fictional and belongs to a component that checks
goal poses:

.. code-block:: rst

   .. uc:: The engineer learns at once that a goal is unreachable
      :id: UC-BLA-001
      :actor: Test engineer

      **Situation:** the engineer prepares a test run and sets a goal beside the road.

      **What happens:** the component compares the goal with the map before planning starts.

      **Result:** within a moment the engineer reads that the goal is outside every lane.

      **If it goes wrong:** without a map the component says so, and accepts nothing.

The ID starts with ``UC`` and the three letters on your page. Number yours from 001.

All use cases
-------------

.. needtable::
   :types: uc
   :columns: id, title, actor, derives_back as "Requirements"
   :style: table
   :filter_warning: None written yet.
