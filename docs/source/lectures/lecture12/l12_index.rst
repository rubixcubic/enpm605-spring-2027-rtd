=====================================================
L12: Coordinate Frames, TF2, and Mobile Robot Control
=====================================================

Overview
--------

Lecture 11's action server only pretended to drive. In this lecture we drive
a simulated Husarion ROSbot in Gazebo Harmonic, to a goal in front of
the competition's task site. We start with a robot's pose: a position
and a quaternion. We then start the simulation and RViz2, drive the
robot with ``/cmd_vel``, and check the differential drive model against
the wheel speeds Gazebo reports. Odometry adds up the robot's motion and
drifts, measured against Gazebo's own pose of the robot: wheel-only
odometry drifts, and the robot's filter (an EKF with an IMU) stays close. A proportional
controller drives the robot to the goal, with three gains compared. The
last two parts are coordinate frames (REP 105 and the robot's frame tree)
and TF2: a static broadcaster that makes the goal a frame, a listener
that finds the goal from the robot, and the same controller with TF2
doing the geometry.


.. admonition:: Learning Objectives
   :class: learning-objectives

   By the end of this lecture, you will be able to:

   - Describe a robot's pose with a position and a quaternion, and
     convert a yaw to a quaternion and back.
   - Start the Husarion ROSbot in Gazebo Harmonic, drive it with
     ``/cmd_vel``, and show its data in RViz2.
   - Compute wheel speeds from a linear and an angular velocity with the
     differential drive model.
   - Read odometry, and say why it drifts.
   - Write a proportional controller that drives the robot to a goal.
   - Broadcast a static transform, look up a transform with a listener,
     and read the frame tree.


.. toctree::
   :hidden:
   :maxdepth: 2
   :titlesonly:

   l12_lecture
   l12_exercises
   l12_quiz
   l12_references

Next Steps
----------

- In the next lecture (**May 4**), we will cover
  :doc:`L13: Mapping and Navigation </lectures/lecture13/l13_index>`.
- **Team Project 2** is due at the next class (**May 4**), and the
  **Final Project** is posted that day (:doc:`Assignments </assignments/index>`).
- **Pre-work:**

  - Set up the ROSbot simulation once: the steps are on the
    :ref:`ROS 2 setup page <setup-rosbot>` (``sudo apt install
    ros-jazzy-ros-gz``, then ``rosdep install``, ``colcon build`` and
    ``source``).
  - ``git pull`` in the
    `ROS repository <https://github.com/rubixcubic/enpm605-spring-2027-ros>`_,
    build it, start the arena, and run every executable of
    ``lecture12/``.
  - Install Nav2 and SLAM Toolbox for Lecture 13: the two steps are on
    the :ref:`ROS 2 setup page <setup-nav2>`.
  - Complete the Lecture 12 :doc:`Python exercises <l12_exercises>`,
    Exercises 3 and 4 included, and the :doc:`self-check quiz <l12_quiz>`.
  - Read "Reference Counting" in the
    :doc:`Memory reading </reading_material/memory/mem_lecture>`:
    ``go_to_goal`` replaces its pose tuple about 20 times a second, and
    each old tuple is freed when its reference count drops to 0.
