====================================================
L14: Behavior Trees
====================================================

.. note::

   **Tentative.** This lecture is planned for **Tuesday, May 11, 2027**.
   Its topics may change. The lecture page, exercises, quiz, and
   references are posted when the slides are ready.

Overview
--------

In this lecture we cover behavior trees, the tool the Final Project uses to
decide what the robot does next. You build a tree with ``py_trees`` that
sends the robot to a sequence of waypoints through Nav2, reacts to
events, and lets a high-priority task interrupt the patrol.

Planned Topics
--------------

- Behavior tree concepts
- ``py_trees`` and ``py_trees_ros``
- Calling a Nav2 action server from a tree: ``NavigateToPose``
- A patrol: a sequence of waypoints
- Reacting to events
- A high-priority task that interrupts the patrol

Next Steps
----------

- This is the last lecture. The Final Project is due on **May 18**: see the
  :doc:`syllabus </syllabus/syllabus>`.
