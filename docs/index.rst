ODD Departure Check
===================

A runtime monitor for Autoware that decides whether the vehicle is inside its
operational design domain (ODD) and predicts, early enough to react, that it is
about to leave it.

.. grid:: 1 1 3 3
   :gutter: 3

   .. grid-item-card:: Requirements
      :link: requirements/index
      :link-type: doc

      What the monitor must do, and the use cases behind it.

   .. grid-item-card:: Architecture
      :link: docs/index
      :link-type: doc

      How it is built, in the twelve arc42 chapters, and how we work.

   .. grid-item-card:: Tests
      :link: tests/index
      :link-type: doc

      How every requirement and architecture element is checked.

The research question
---------------------

   How early and how reliably can an ODD departure be predicted from information
   available on board, and what does earlier warning cost in false alarms?

New here? Read :doc:`docs/process/project_brief`, then
:doc:`docs/process/development_process`.

.. toctree::
   :hidden:
   :caption: Specification

   requirements/index
   docs/index
   tests/index
   traceability

.. toctree::
   :hidden:
   :caption: How we work

   docs/process/project_brief
   docs/process/development_process
   docs/process/writing_requirements
   docs/process/working_with_ai
   docs/process/test_environment
