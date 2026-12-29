====================================================
L13: Self-Check Quiz
====================================================

This self-check quiz covers Lecture 13. It is practice: it is not graded.

.. note::

   **Instructions:**

   - Multiple choice questions have exactly one correct answer.
   - True/False questions ask whether the statement is correct as
     written.
   - Answer first, then open the dropdown.


----


Multiple Choice
===============


.. admonition:: Question 1
   :class: hint

   The saved map has its origin at (−0.974, −2.095) m, cells of 0.05 m, and
   row 0 at the bottom. Which cell holds the point (3.39, 0.97) m?

   A. Row 61, column 87
   B. Row 87, column 61
   C. Row 62, column 88
   D. Row 60, column 86

.. dropdown:: Answer
   :class-container: sd-border-success

   **A**

   *Explanation:* Column: (3.39 + 0.974) / 0.05 = 87.28, so 87. Row: (0.97 + 2.095) / 0.05 = 61.3, so 61. Both are rounded down. ``map_grid.py`` printed ``row 61, column 87`` ("Step 2: From a Point to Its Cell, and Back"). Row 87, column 61 swaps the two; rounding up gives 88 and 62.


.. admonition:: Question 2
   :class: hint

   On the 10.3 m mapping loop, how far from Gazebo's pose did the robot's
   odometry end in 5 runs?

   A. Wheel-only odometry (``/odometry/wheels``): 0.3 to 0.8 cm. The EKF's (``/odometry/filtered``): 77.5 to 79.7 cm
   B. Both stayed within 1 cm
   C. Wheel-only odometry: 77.5 to 79.7 cm. The EKF's: 0.3 to 0.8 cm
   D. SLAM Toolbox's pose was closer to Gazebo's than the EKF's in every run

.. dropdown:: Answer
   :class-container: sd-border-success

   **C**

   *Explanation:* The recorded runs gave ``wheels: 77.5 to 79.7 cm`` and ``filtered: 0.3 to 0.8 cm`` ("Wheel Odometry Drifts, the EKF Does Not"). SLAM's pose was closer than the EKF's in run 1 only, so the deck does not say that SLAM beats the EKF.


.. admonition:: Question 3
   :class: hint

   The ROSbot's ``/cmd_vel`` is a ``TwistStamped``. Which command lets you
   drive it with the keyboard?

   A. ``ros2 run teleop_twist_keyboard teleop_twist_keyboard``
   B. ``ros2 run teleop_twist_keyboard teleop_twist_keyboard --ros-args -p stamped:=true``
   C. ``ros2 run teleop_twist_keyboard teleop_twist_keyboard --ros-args -p use_sim_time:=true``
   D. ``ros2 run teleop_twist_keyboard teleop_twist_keyboard --ros-args -r cmd_vel:=cmd_vel_nav``

.. dropdown:: Answer
   :class-container: sd-border-success

   **B**

   *Explanation:* The ROSbot's ``/cmd_vel`` is a ``TwistStamped``, and ``teleop_twist_keyboard`` sends one only with the parameter ``stamped:=true`` ("Step 2: Drive Around the Sandbox"). The deck tested this command: the robot moved, and ``ros2 topic info -v /cmd_vel`` showed the type ``TwistStamped``.


.. admonition:: Question 4
   :class: hint

   ``map_server`` reads a pixel of 205 from ``sandbox.pgm``, with
   ``negate: 0``, ``occupied_thresh: 0.65`` and ``free_thresh: 0.196``.
   Which cell value does it publish?

   A. 0 (free)
   B. 100 (occupied)
   C. −1 (unknown)
   D. 205

.. dropdown:: Answer
   :class-container: sd-border-success

   **C**

   *Explanation:* p = (255 − 205) / 255 = 0.19608. That is not above 0.65, so the cell is not occupied. It is above 0.196, so it is not free. Every other p is unknown: −1 ("The Two Files: sandbox.yaml and sandbox.pgm").


.. admonition:: Question 5
   :class: hint

   Why does the course have its own ``nav2_rosbot.yaml``, and not Nav2's
   ``nav2_params.yaml``?

   A. Nav2 has no default parameter file
   B. The ROSbot needs a faster MPPI controller than Nav2's default
   C. Nav2's file assumes frames, topics and a velocity type that the ROSbot does not have, so 17 lines changed
   D. Gazebo does not read Nav2's file

.. dropdown:: Answer
   :class-container: sd-border-success

   **C**

   *Explanation:* ``nav2_rosbot.yaml`` is Nav2's file with 17 lines changed: the ROSbot has other frames (``base_link``) and topics (``/odometry/filtered``, ``/scan_filtered``), a ``TwistStamped`` velocity (``enable_stamped_cmd_vel: true``), and a smaller body ("A Parameter File for the ROSbot"). Without the stamped flag, or the frame of AMCL, navigation never becomes active. The MPPI limits are Nav2's own, kept.


.. admonition:: Question 6
   :class: hint

   Why is the local costmap in the ``odom`` frame, and the global costmap in
   the ``map`` frame?

   A. ``odom`` never jumps, so a jump of ``map`` → ``odom`` does not move the obstacles under the robot
   B. ``odom`` covers the whole map, and ``map`` only 3 m by 3 m
   C. ``map`` is updated 5 times a second, and ``odom`` once
   D. The controller cannot read the ``map`` frame

.. dropdown:: Answer
   :class-container: sd-border-success

   **A**

   *Explanation:* The local costmap is 3 m by 3 m around the robot, updated 5 times a second, and it is in ``odom``, which never jumps. The global costmap covers the whole map, in ``map``, and is updated once a second ("The Global and the Local Costmap").


.. admonition:: Question 7
   :class: hint

   NavFn has ``tolerance: 0.5``. A goal is in unknown space the robot cannot
   reach, but a reachable cell is within 0.5 m of it in x and in y. What
   does the planner do?

   A. It refuses the goal with an error
   B. It still returns a plan, ending near the goal
   C. It moves the goal to the map's origin
   D. It returns the error ``GOAL_OUTSIDE_MAP``

.. dropdown:: Answer
   :class-container: sd-border-success

   **B**

   *Explanation:* "A goal the robot cannot reach still gets a plan if a reachable cell is within 0.5 m in x and in y" ("The Planner: NavFn, on the Global Costmap"). ``GOAL_OUTSIDE_MAP`` is for a goal off the map, like (7.0, 0.5).


.. admonition:: Question 8
   :class: hint

   The goal (−0.8, −1.9) is in unknown space, 1.32 m from the nearest cell
   the robot can reach. NavFn's tolerance is 0.5 m. How does the goal end?

   A. SUCCEEDED, with the robot at the goal
   B. ABORTED at once, with error 204
   C. Refused: ``Goal refused``
   D. ABORTED with error 208, ``NO_VALID_PATH``, after the robot spun, waited and backed up

.. dropdown:: Answer
   :class-container: sd-border-success

   **D**

   *Explanation:* 1.32 m is more than the 0.5 m of the tolerance, so the planner finds no path. The robot ran recoveries (spin, wait, backup) and the goal ended ``ABORTED after 21.3 s, error_code=208`` in run 1; in 10 runs it took 20.8 to 24.5 s ("A Goal Behind the Wall: Recoveries, Then ABORTED"). Error 204 is for a goal outside the map, and it fails at once.


.. admonition:: Question 9
   :class: hint

   ``nav_client`` sends the goal (−0.3, −1.4), in unknown space 0.64 m from
   the nearest cell the robot can reach. In run 2, the result is
   ``SUCCEEDED after 34.8 s``. Where was the robot, in all 10 runs?

   A. At the goal, within 0.05 m
   B. 0.68 to 0.91 m from the goal
   C. Within 0.25 m of the goal, the goal checker's tolerance
   D. 0.10 to 0.18 m from the goal, as at the task site

.. dropdown:: Answer
   :class-container: sd-border-success

   **B**

   *Explanation:* "SUCCEEDED does not mean the robot is at the goal: in all 10 runs it stood 0.68 to 0.91 m away" ("SUCCEEDED Does Not Mean Arrived"). The runs also differed: 7 SUCCEEDED and 3 ABORTED. Read the robot's pose and compare it with the goal. 0.10 to 0.18 m is the task site's result.


.. admonition:: Question 10
   :class: hint

   In ``nav_client``'s first run to the task site, the line at ``t=0 s``
   says ``0.00 m to go``, and the line at ``t=1 s`` says ``4.40 m to go``.
   Why?

   A. The robot was at the goal at t=0
   B. No plan existed yet at t=0, and 4.40 m is the length of the plan
   C. 4.40 m is the straight line to the goal
   D. The distance is in centimeters at t=0

.. dropdown:: Answer
   :class-container: sd-border-success

   **B**

   *Explanation:* "At t = 0, '0.00 m to go': no plan yet. One second later, 4.40 m: the plan's length, more than the 3.74 m straight line" ("Run: From the Start to the Task Site").


True/False
==========


.. admonition:: Statement 1
   :class: hint

   In the five mapping runs, SLAM Toolbox's pose ended closer to Gazebo's
   than the EKF's odometry in every run.

.. dropdown:: Answer
   :class-container: sd-border-success

   **False**

   *Explanation:* In the five mapping runs SLAM's pose ended farther from Gazebo's than the EKF's in every run: 0.6 to 1.5 cm against 0.1 to 0.7 cm (run 1: 0.6 cm against 0.1 cm). The numbers are in ``outputs/slam_end.txt``. In the five longer drives of the slide "Wheel Odometry Drifts, the EKF Does Not", SLAM's pose was closer in run 1 only.


.. admonition:: Statement 2
   :class: hint

   ``map_saver_cli`` can save a map that SLAM Toolbox published before the
   saver started.

.. dropdown:: Answer
   :class-container: sd-border-success

   **True**

   *Explanation:* The saver's subscription is ``RELIABLE`` and ``TRANSIENT_LOCAL``, and SLAM Toolbox offers the same, so a late subscriber still gets the last map ("Saving: map_saver_cli and Lecture 11's QoS").


.. admonition:: Statement 3
   :class: hint

   After the initial pose (0, 0) was sent, AMCL answered with
   ``x=0.02 y=0.00``. This is its own estimate, not a copy of the message.

.. dropdown:: Answer
   :class-container: sd-border-success

   **True**

   *Explanation:* "AMCL answered with its own estimate, not a copy of the message" ("Nav2 Waits for the Initial Pose"). The message said 0 and 0.


.. admonition:: Statement 4
   :class: hint

   The goal (7.0, 0.5) is outside the map. Nav2 runs its recoveries before it
   ends the goal with ABORTED.

.. dropdown:: Answer
   :class-container: sd-border-success

   **False**

   *Explanation:* The goal ended ``ABORTED after 0.0 s, error_code=204`` (``GOAL_OUTSIDE_MAP``), and no recovery ran: before each recovery, the tree asks ``WouldAPlannerRecoveryHelp``, and a goal outside the map is not one a recovery can fix ("A Goal Outside the Map Fails at Once").
