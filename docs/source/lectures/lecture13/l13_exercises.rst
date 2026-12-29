====================================================
L13: Python Exercises
====================================================

Four exercises on Lecture 13. Exercises 1 and 2 are
the exercises from the slides; Exercises 3 and 4 are for after class. Do
them in your workspace, ``~/ros_ws``, in terminals where ROS 2 and the
workspace are sourced, ``ROS_DOMAIN_ID`` is your own number, and
``ROS_AUTOMATIC_DISCOVERY_RANGE`` is ``LOCALHOST`` (Lecture 9). The ROS
repository must be pulled and built (its ``lecture13/`` packages).
Exercises 2 to 4 need Nav2 running on the saved map, with the initial pose
sent:

.. code-block:: bash

   ros2 launch competition_nav nav_launch.py
   ros2 run competition_nav initial_pose

.. note::

   Try each exercise before you open its solution. Every output in a
   solution was printed by running the solution, with
   ``ROS_DOMAIN_ID=77``, in a new simulation for each run, and with the
   Gazebo window and RViz2 not started (the launch arguments ``gui`` and
   ``rviz`` set to ``false``). You can leave them on. Exercise 4's node
   was run by path with ``python3``; in your own package, give it an entry
   point instead. The times in Exercises 2 and 3 are simulation time:
   ``nav_client`` reports Nav2's ``navigation_time``. The times in
   Exercise 4 follow the computer's clock: its node was started with
   ``python3``, without ``use_sim_time``.


----


.. dropdown:: Exercise 1: Cells, Pixels, and Costs
    :icon: gear
    :class-container: sd-border-primary
    :class-title: sd-font-weight-bold

    **Goal**

    Read an occupancy grid and a costmap with numbers: find a cell, turn a
    pixel into a cell value, and compute an inflation cost.

    **Tasks**

    By hand first, then check with ``grid_math`` in Python. Use
    ``sandbox.yaml`` and the inflation formula of the lecture.

    1. Gazebo put the robot at (3.50, 1.02) in the map frame at the end of
       run 1. Which row and column of the map hold that point?
    2. What is the center of the map's cell (0, 0), in the map frame?
    3. Which value does ``map_server`` give to a pixel of 0, of 205, and
       of 254? Show p for each.
    4. What does the inflation layer cost at 0.40 m from the nearest
       lethal cell? At 0.75 m?

    .. dropdown:: Solution
        :class-container: sd-border-success

        The map's settings are in ``sandbox.yaml``: ``resolution`` 0.05 m,
        ``origin`` (−0.974, −2.095), ``occupied_thresh`` 0.65 and
        ``free_thresh`` 0.196.

        1. Column: (3.50 + 0.974) / 0.05 = 89.48, so 89. Row:
           (1.02 + 2.095) / 0.05 = 62.3, so 62. Both are rounded down.
        2. The origin is the corner of cell (0, 0). Its center is half a
           cell further: −0.974 + 0.025 = −0.949 and
           −2.095 + 0.025 = −2.070, so (−0.949, −2.070).
        3. With ``negate: 0``, p = (255 − x) / 255.

           - Pixel 0: p = 255 / 255 = 1.0, above 0.65: occupied, 100.
           - Pixel 205: p = 50 / 255 = 0.19608. It is above 0.196, so it is
             not free, and below 0.65, so it is not occupied: unknown, −1.
           - Pixel 254: p = 1 / 255 = 0.00392, below 0.196: free, 0.

        4. The formula has k = 3.0, an inscribed radius r = 0.1667 m, and
           an inflation radius R = 0.70 m (lecture, "Inflation: The Cost
           Falls with Distance").

           - At 0.40 m: 0.40 − 0.1667 = 0.2333, and 3.0 × 0.2333 = 0.700.
             Then e\ :sup:`−0.700` = 0.497 and 252 × 0.497 = 125.1, so
             125.
           - At 0.75 m: this is past R = 0.70 m, so the cost is 0.

        The check, ``ex1_check.py``, run by path in a terminal where the
        workspace is sourced:

        .. code: exercises/ex1_check.py all

        .. code-block:: python
           :caption: ex1_check.py

           """Exercise 1: check the hand answers with grid_math."""

           import os

           from ament_index_python.packages import get_package_share_directory
           from competition_nav.grid_math import (cell_to_point, inflation_cost,
                                                  point_to_cell)

           maps = os.path.join(get_package_share_directory('competition_nav'), 'maps')
           with open(os.path.join(maps, 'sandbox.yaml')) as f:
               info = dict(line.split(': ', 1) for line in f.read().splitlines())
           RES = float(info['resolution'])
           ORIGIN = tuple(float(v) for v in info['origin'].strip('[]').split(',')[:2])
           print('origin:', ORIGIN, 'resolution:', RES)

           col, row = point_to_cell(3.50, 1.02, ORIGIN, RES)  # Gazebo, run 1
           print(f'task 1: (3.50, 1.02) is in row {row}, column {col}')
           x, y = cell_to_point(0, 0, ORIGIN, RES)
           print(f'task 2: center of row 0, column 0: ({x:.3f}, {y:.3f})')
           for pixel in (0, 205, 254):  # The three values map_saver_cli writes
               p = (255 - pixel) / 255
               value = 100 if p > 0.65 else 0 if p < 0.196 else -1
               print(f'task 3: pixel {pixel}: p = {p:.5f}, cell value {value}')
           for d in (0.40, 0.75):  # m from the nearest obstacle
               print(f'task 4: cost at {d} m:', inflation_cost(d, 0.1667, 3.0, 0.70))

        .. output: exercises/ex1_check.txt all

        .. code-block:: text

           origin: (-0.974, -2.095) resolution: 0.05
           task 1: (3.50, 1.02) is in row 62, column 89
           task 2: center of row 0, column 0: (-0.949, -2.070)
           task 3: pixel 0: p = 1.00000, cell value 100
           task 3: pixel 205: p = 0.19608, cell value -1
           task 3: pixel 254: p = 0.00392, cell value 0
           task 4: cost at 0.4 m: 125
           task 4: cost at 0.75 m: 0


.. dropdown:: Exercise 2: A Goal on a Pillar
    :icon: gear
    :class-container: sd-border-primary
    :class-title: sd-font-weight-bold

    **Goal**

    Send a goal that sits inside a pillar, and see that SUCCEEDED does not
    mean that the robot arrived.

    **Tasks**

    Nav2 running on the saved map, the initial pose sent. The robot
    spawns at (−2.0, −0.5) in Gazebo's world, facing x, where the map
    frame's origin is.

    1. Send the robot to the task site with ``nav_client``.
    2. The pillar at (1.1, 1.1) in Gazebo's world: where is its center in
       the map frame?
    3. Predict: what does ``nav_client`` print for a goal at that center?
       SUCCEEDED or ABORTED, and which error code?
    4. Run it. Then ``ros2 run tf2_ros tf2_echo map base_link``: how far
       from the goal did the robot stop? Explain it.

    .. dropdown:: Solution
        :class-container: sd-border-success

        1. The command, and the last line of one recording:

        .. code-block:: bash

           ros2 run competition_nav nav_client

        .. output: nav/run1/nav.txt 16

        .. code-block:: text

           [INFO] [nav_client]: Result: SUCCEEDED after 13.6 s, error_code=0

        2. The map frame's origin is where the robot spawned, at
           (−2.0, −0.5) in Gazebo's world. A point in the map frame is the
           Gazebo point plus (2.0, 0.5): (1.1 + 2.0, 1.1 + 0.5) = (3.1, 1.6).

        3. The lidar sees only the surface of a pillar, so the inside of a
           pillar is unknown space on the map (lecture, "The Sandbox,
           Mapped"). The planner has ``tolerance: 0.5`` and
           ``allow_unknown: true``: a goal the robot cannot reach still gets
           a plan if a reachable cell is within 0.5 m in x and in y. On the
           recorded map, the nearest reachable cell to (3.1, 1.6) is 0.27 m
           away:

        .. output: n_goal_check.txt 2

        .. code-block:: text

           pillar (3.1, 1.6): unknown, 0.27 m from a reachable cell, 1.50 m from the map's edge

        .. output: nav/run1/nav_pillar.txt all

        .. code-block:: text

           [INFO] [nav_client]: Goal accepted
           [INFO] [nav_client]: t=0 s at (3.40, 0.98): 0.00 m to go, recoveries 0
           [INFO] [nav_client]: t=1 s at (3.37, 0.98): 1.06 m to go, recoveries 0
           [INFO] [nav_client]: t=2 s at (3.40, 0.99): 1.01 m to go, recoveries 0
           [INFO] [nav_client]: t=3 s at (3.49, 1.12): 0.86 m to go, recoveries 0
           [INFO] [nav_client]: t=4 s at (3.49, 1.52): 0.43 m to go, recoveries 0
           [INFO] [nav_client]: t=5 s at (3.35, 1.75): 0.10 m to go, recoveries 0
           [INFO] [nav_client]: t=6 s at (3.30, 1.84): 0.00 m to go, recoveries 0
           [INFO] [nav_client]: t=7 s at (3.33, 1.83): 0.06 m to go, recoveries 0
           [INFO] [nav_client]: Result: SUCCEEDED after 7.6 s, error_code=0

        4. ``tf2_echo map base_link`` right after that run printed one
           reading, the robot at (3.377, 1.786):

        .. output: nav/run1/tf_pillar.txt all

        .. code-block:: text

           At time 84.204000000
           - Translation: [3.377, 1.786, 0.000]
           - Rotation: in Quaternion (xyzw) [0.000, 0.000, -0.019, 1.000]
           - Rotation: in RPY (radian) [0.000, 0.000, -0.038]
           - Rotation: in RPY (degree) [0.000, 0.000, -2.160]
           - Matrix:
             0.999  0.038  0.000  3.377
            -0.038  0.999 -0.000  1.786
            -0.000  0.000  1.000  0.000
             0.000  0.000  0.000  1.000

        .. output: exercises/ex2_pillar_runs.txt all

        .. code-block:: text

           run 1 pillar: Result: SUCCEEDED after 7.6 s, error_code=0; stopped at (3.377, 1.786), 0.33 m from the goal
           run 2 pillar: Result: SUCCEEDED after 8.4 s, error_code=0; stopped at (3.250, 1.926), 0.36 m from the goal
           run 3 pillar: Result: SUCCEEDED after 7.2 s, error_code=0; stopped at (3.344, 1.858), 0.36 m from the goal
           run 4 pillar: Result: SUCCEEDED after 7.7 s, error_code=0; stopped at (3.457, 1.813), 0.42 m from the goal
           run 5 pillar: Result: SUCCEEDED after 7.4 s, error_code=0; stopped at (3.328, 1.891), 0.37 m from the goal
           run 6 pillar: Result: SUCCEEDED after 7.3 s, error_code=0; stopped at (3.362, 1.836), 0.35 m from the goal
           run 7 pillar: Result: SUCCEEDED after 7.2 s, error_code=0; stopped at (3.366, 1.835), 0.35 m from the goal
           run 8 pillar: Result: SUCCEEDED after 7.9 s, error_code=0; stopped at (3.338, 1.844), 0.34 m from the goal
           run 9 pillar: Result: SUCCEEDED after 7.5 s, error_code=0; stopped at (3.300, 1.896), 0.36 m from the goal
           run 10 pillar: Result: SUCCEEDED after 7.2 s, error_code=0; stopped at (3.383, 1.860), 0.38 m from the goal

        The goal was never reached, and the result still says SUCCEEDED.
        The goal is 0.27 m from the nearest reachable cell, inside the
        planner's tolerance of 0.5 m, so a plan can end near the pillar,
        not on it (the plan of this goal was not recorded). The robot
        stopped 0.33 to 0.42 m from the goal by AMCL's pose, the one in the
        lines above, and 0.40 to 0.46 m by Gazebo's pose
        (``nav/run*/truth_pillar.txt``, moved into the map frame). Both are
        more than the goal checker's 0.25 m. The lecture's reading is that the goal checker
        compares the robot with the end of the path, not with the goal. It
        could not confirm this, because the controller server's source is
        not installed. In a program that uses Nav2, do not take SUCCEEDED as
        proof that the robot is at the goal: read its pose, and compare it
        with the goal.


.. dropdown:: Exercise 3: A Wrong Initial Pose
    :icon: gear
    :class-container: sd-border-primary
    :class-title: sd-font-weight-bold

    **Goal**

    Tell AMCL a start pose that is wrong, and see what its particles and
    Nav2 do with it.

    **Tasks**

    Restart the simulation and Nav2. The robot stands at the origin of the
    map frame. In place of the default initial pose, send a wrong one:

    .. code-block:: bash

       ros2 run competition_nav initial_pose --ros-args -p x:=0.5 -p y:=0.3

    In a third terminal, run ``ros2 run competition_nav amcl_watch``. Then
    send the task site with ``nav_client``.

    1. How far is the pose you sent from the true pose?
    2. Predict: does Nav2 become active? Does the goal succeed? Does AMCL's
       estimate keep its error, or lose it as the robot drives?
    3. Run it. Read the first and the last line of ``amcl_watch``, and the
       first lines of ``nav_client``.

    .. dropdown:: Solution
        :class-container: sd-border-success

        1. The pose you sent is √(0.5² + 0.3²) = 0.583 m from the origin.
           AMCL's own first reading was (0.45, 0.27): √(0.45² + 0.27²) =
           0.52 m from the origin (52 to 53 cm in the three runs below).

        2. The recordings answer this for 3 runs, each in a new simulation.
           The initial pose that was sent, and AMCL's answer, in run 1:

        .. output: wrong/run1/initial_pose.txt all

        .. code-block:: text

           [INFO] [initial_pose]: Sent initial pose: x=0.50 y=0.30 yaw=0.0
           [INFO] [initial_pose]: AMCL: x=0.45 y=0.27 yaw=-0.5

        .. output: wrong/run1/watch.txt 1,24

        .. code-block:: text

           [INFO] [amcl_watch]: t=20.3 n=2000 mean=(0.45, 0.27) spread=0.70
           [INFO] [amcl_watch]: t=46.2 n=1130 mean=(3.21, 0.99) spread=0.45

        The first and the last cloud of ``amcl_watch`` in run 1: 2000
        particles and a spread of 0.70 m at the start, then 1130 particles
        and a spread of 0.45 m near the task site. In all three runs, the
        first cloud had 2000 particles, a spread of 0.70 m, and a mean of
        (0.45, 0.27) or (0.45, 0.28).

        The goal, in run 1. At t=0, the pose is AMCL's wrong one. One second
        later, the distance to go is 3.92 m, not the 4.40 m of the lecture's
        run from the correct start. Nav2 plans from the pose AMCL gives it.

        .. output: wrong/run1/nav.txt 1-3,15

        .. code-block:: text

           [INFO] [nav_client]: Goal accepted
           [INFO] [nav_client]: t=0 s at (0.45, 0.27): 0.00 m to go, recoveries 0
           [INFO] [nav_client]: t=1 s at (0.42, 0.27): 3.92 m to go, recoveries 0
           [INFO] [nav_client]: t=13 s at (3.20, 0.95): 0.40 m to go, recoveries 0

        3. The three runs, with the distance between AMCL and Gazebo's pose
           (moved into the map frame) at the end:

        .. output: exercises/ex3_runs.txt all

        .. code-block:: text

           run 1: start amcl (0.45, 0.27), 52 cm off; SUCCEEDED after 13.5 s; end amcl (3.41, 1.02), gz (3.49, 1.09), 10.3 cm apart
           run 2: start amcl (0.45, 0.27), 53 cm off; SUCCEEDED after 13.2 s; end amcl (3.41, 1.02), gz (3.48, 1.06), 8.9 cm apart
           run 3: start amcl (0.46, 0.28), 53 cm off; SUCCEEDED after 13.2 s; end amcl (3.40, 1.04), gz (3.50, 1.05), 10.0 cm apart

        Nav2 accepted the goal and all three ended SUCCEEDED, after 13.2 to
        13.5 s. At the end, AMCL was 8.9 to 10.3 cm from Gazebo's pose,
        inside the 6.9 to 14.6 cm of the ten runs from the correct start in
        the lecture. The start error of 52 to 53 cm did not stay: AMCL's
        estimate moved to the true pose as the robot drove (the nav
        feedback of run 1 shows it, from (0.45, 0.27) at t=0 to
        (3.20, 0.95) at t=13). AMCL's update step weighs each particle by
        how well its scan matches the real scan (the lecture's section on
        AMCL).
        These runs show the estimate, and they do not test that reason.
        The runs took 13.2 to 13.5 s, against 13.6 to 15.9 s from the
        correct start. The recordings do not say why.

        These are three runs with one wrong pose, 0.58 m from the true
        one, and a spread of 0.5 m (the node's ``sigma_m``). A pose much
        farther from the true one was not tried: the lecture does not say
        what AMCL does then.


.. dropdown:: Exercise 4: A Patrol of Three Goals
    :icon: gear
    :class-container: sd-border-primary
    :class-title: sd-font-weight-bold

    **Goal**

    Send Nav2 one goal after another from one node.

    **Tasks**

    Nav2 running on the saved map, the initial pose sent (the correct one).
    Write ``ex4_patrol.py``, a node that sends three goals in the ``map``
    frame, each one when the last is over:

    - Goal 1: the task site, (3.6, 1.0).
    - Goal 2: a spot near the top corridor, (1.45, 2.15).
    - Goal 3: home, (0.0, 0.0).

    Start from ``nav_client``'s pattern (a goal, a goal response, a
    result). The node logs each goal when it sends it, and
    ``reached`` or ``failed`` with the time when it ends. It stops at the
    first failure, or after goal 3.

    1. Predict which goal takes the longest, and where the robot ends.
    2. Run the node by path, in a terminal where the workspace is sourced:
       ``python3 ex4_patrol.py``.
    3. Compare the three times with your prediction.

    .. dropdown:: Solution
        :class-container: sd-border-success

        1. The node:

        .. code: exercises/ex4_patrol.py all

        .. code-block:: python
           :caption: ex4_patrol.py

           """Exercise 4: a patrol that sends Nav2 one goal after another."""

           from action_msgs.msg import GoalStatus
           from nav2_msgs.action import NavigateToPose
           import rclpy
           from rclpy.action import ActionClient
           from rclpy.executors import ExternalShutdownException
           from rclpy.node import Node

           # The task site, a spot near the top corridor, and home, in map, m (chosen)
           PATROL = [(3.6, 1.0), (1.45, 2.15), (0.0, 0.0)]


           class Patrol(Node):
               """Sends the next goal when the last one is over, then stops."""

               def __init__(self):
                   super().__init__('patrol')
                   self._index = 0
                   self._client = ActionClient(self, NavigateToPose, 'navigate_to_pose')
                   self._client.wait_for_server()
                   self._send()

               def _send(self):
                   x, y = PATROL[self._index]
                   goal = NavigateToPose.Goal()
                   goal.pose.header.frame_id = 'map'
                   goal.pose.pose.position.x = x
                   goal.pose.pose.position.y = y  # Orientation: w = 1, facing x
                   self._start = self.get_clock().now()
                   self.get_logger().info(f'Goal {self._index + 1}: ({x}, {y})')
                   future = self._client.send_goal_async(goal)
                   future.add_done_callback(self._on_goal_response)

               def _on_goal_response(self, future):
                   goal_handle = future.result()
                   if not goal_handle.accepted:
                       self.get_logger().info('Goal refused')
                       rclpy.shutdown()
                       return
                   goal_handle.get_result_async().add_done_callback(self._on_result)

               def _on_result(self, future):
                   status = future.result().status
                   took = (self.get_clock().now() - self._start).nanoseconds / 1e9
                   ok = status == GoalStatus.STATUS_SUCCEEDED
                   self.get_logger().info(
                       f'Goal {self._index + 1}: {"reached" if ok else "failed"} '
                       f'after {took:.1f} s')
                   self._index += 1
                   if not ok or self._index == len(PATROL):
                       rclpy.shutdown()  # Stop at the first failure, or at the end
                       return
                   self._send()


           def main(args=None):
               rclpy.init(args=args)
               node = Patrol()
               try:
                   rclpy.spin(node)
               except (KeyboardInterrupt, ExternalShutdownException):
                   pass
               except Exception:  # Ctrl+C can also end spin() with an RCLError
                   if rclpy.ok():  # ROS 2 still running: a real error
                       raise
               finally:
                   node.destroy_node()
                   rclpy.try_shutdown()


           if __name__ == '__main__':
               main()

        2. One recording, run 1:

        .. output: patrol/run1/patrol.txt all

        .. code-block:: text

           [INFO] [patrol]: Goal 1: (3.6, 1.0)
           [INFO] [patrol]: Goal 1: reached after 14.1 s
           [INFO] [patrol]: Goal 2: (1.45, 2.15)
           [INFO] [patrol]: Goal 2: reached after 16.1 s
           [INFO] [patrol]: Goal 3: (0.0, 0.0)
           [INFO] [patrol]: Goal 3: reached after 11.2 s

        3. Three runs, each in a new simulation (the first block above is run 1):

        .. output: exercises/ex4_runs.txt all

        .. code-block:: text

           run 1: Goal 1: reached after 14.1 s; Goal 2: reached after 16.1 s; Goal 3: reached after 11.2 s
           run 2: Goal 1: reached after 14.3 s; Goal 2: reached after 17.2 s; Goal 3: reached after 10.2 s
           run 3: Goal 1: reached after 13.9 s; Goal 2: reached after 16.0 s; Goal 3: reached after 9.6 s

        All 9 goals were reached. Goal 2 took the longest in all three runs
        (16.0 to 17.2 s), and goal 3 the shortest (9.6 to 11.2 s). Goal 1
        took 13.9 to 14.3 s. The recordings did not keep the length of each
        plan, so they do not say why goal 2 took longest. The times follow
        the computer's clock, because the node ran without
        ``use_sim_time``.

        The robot's end pose, from Gazebo's pose after goal 3, moved into
        the map frame (plus (2.0, 0.5)):

        .. list-table::
           :header-rows: 1

           * - Run
             - Gazebo's pose
             - Map frame
             - From home
           * - 1
             - (−1.989, −0.535)
             - (0.011, −0.035)
             - 3.7 cm
           * - 2
             - (−1.895, −0.503)
             - (0.105, −0.003)
             - 10.5 cm
           * - 3
             - (−1.942, −0.476)
             - (0.058, 0.024)
             - 6.3 cm

        The three goals are free cells of the saved map, so the end poses
        show a robot at home, 3.7 to 10.5 cm from it. Compare Exercise 2,
        where the goal was inside a pillar.
