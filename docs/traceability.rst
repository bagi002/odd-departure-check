Traceability
============

Every requirement is realised by the architecture, and every requirement and every
architecture element has its own test case.

.. code-block:: text

   brief item, use case  <- derives -   requirement  <- satisfies -  architecture element
                                        requirement  - refines ->    larger requirement
                requirement, architecture element    <- verifies -   test case

This page shows the links. The test results, for ``dev`` and for the last release side
by side, are on the `status page <https://bagi002.github.io/odd-departure-check/>`__.

Requirements
------------

.. needtable::
   :types: req
   :columns: id, title, priority, status, refines as "Part of", satisfies_back as "Architecture", verifies_back as "Tests"
   :style: table
   :filter_warning: None.

Requirements without architecture
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A requirement that is split into others is covered through its parts and is not listed.

.. needtable::
   :filter: type == "req" and not satisfies_back and not refines_back
   :columns: id, title, priority
   :style: table
   :filter_warning: None.

Requirements without a test case
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. needtable::
   :filter: type == "req" and not verifies_back and not refines_back
   :columns: id, title, priority
   :style: table
   :filter_warning: None.

Architecture
------------

.. needtable::
   :types: arch
   :columns: id, title, status, satisfies as "Requirements", verifies_back as "Tests"
   :style: table
   :filter_warning: None.

Brief items and use cases
-------------------------

.. needtable::
   :types: brief, uc
   :columns: id, title, derives_back as "Requirements"
   :style: table
   :filter_warning: None.

Map
---

.. needflow::
   :types: req, arch, tc
   :link_types: refines, satisfies, verifies
   :filter_warning: Appears with the first requirement.
