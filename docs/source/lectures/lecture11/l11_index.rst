=========================================================
L11: Parameters, Custom Interfaces, Services, and Actions
=========================================================

Overview
--------

In Lecture 10 we set a parameter's value when a node starts, on a demo node
that keeps any parameter. In this lecture we start with your own nodes:
declaring a parameter with a type, a range, and a description, then
setting it at start, from a file, and while the node runs. We then
define the competition's own message, service, and action in an
interface package, and use them: a service server that assigns tasks
with Lecture 7's battery rules, and an action server that drives a
distance, sends feedback, and accepts a cancel. A service client inside a
node shows why ``call()`` deadlocks in a callback, and an action server
shows why it needs a multi-threaded executor. The last part is Quality of
Service (QoS): which publisher and subscriber settings connect, measured
on seven pairs, and what a subscriber that starts late receives, which
Lecture 13's map saver needs.


.. admonition:: Learning Objectives
   :class: learning-objectives

   By the end of this lecture, you will be able to:

   - Declare a node's parameters with a type, a range, and a
     description; set them at start, from a file, and while the node
     runs.
   - Define a message, a service, and an action in an interface package,
     and use the classes colcon generates.
   - Write a service server and a client that does not block its own
     executor.
   - Write an action server that sends feedback and accepts a cancel,
     and a client that sends a goal and reads the result.
   - Choose a QoS profile (reliability, durability, depth), and predict
     whether a publisher and a subscriber connect.


.. toctree::
   :hidden:
   :maxdepth: 2
   :titlesonly:

   l11_lecture
   l11_exercises
   l11_quiz
   l11_references

Next Steps
----------

- In the next lecture (**Apr 27**), we will cover
  :doc:`L12: Coordinate Frames, TF2, and Mobile Robot Control </lectures/lecture12/l12_index>`.
- **Team Project 1** is due today (**Apr 20**), and **Team Project 2** is
  posted today, due **May 4** (:doc:`Assignments </assignments/index>`).
- **Quiz 4** is at the start of the next class (**Apr 27**).
- **Pre-work:**

  - Set up the simulation that we use in Lecture 12 (Gazebo Harmonic's ROS
    packages and the ROSbot simulation in the course ROS repository): the
    steps are on the :ref:`ROS 2 setup page <setup-rosbot>`.
  - ``git pull`` in the
    `ROS repository <https://github.com/rubixcubic/enpm605-spring-2027-ros>`_,
    build it, and run every executable of ``lecture11/``.
  - Complete the Lecture 11 :doc:`Python exercises <l11_exercises>`,
    Exercise 4 included, and the :doc:`self-check quiz <l11_quiz>`.
  - Read the :doc:`Memory reading </reading_material/memory/mem_index>`'s
    "Objects Live on the Heap" again: a server's battery is one
    attribute of one node object, seen by every request and changed by
    each accepted task.
