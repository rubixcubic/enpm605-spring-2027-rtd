====================================================
ROS 2 Development Environment
====================================================

.. _setup-ros:

ROS 2 is needed starting in **Lecture 9 (April 6)**. The course uses:

.. list-table::
   :header-rows: 1
   :widths: 30 70
   :class: compact-table

   * - Software
     - Install guide
   * - ROS 2 Jazzy Jalisco
     - `Ubuntu (deb packages) <https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html>`_
   * - Gazebo Harmonic
     - `Installing Gazebo with ROS <https://gazebosim.org/docs/harmonic/ros_installation/>`_

ROS 2 Jazzy runs on Ubuntu 24.04, with Ubuntu's Python 3.12.

.. note::

   Install everything natively on Ubuntu 24.04. Docker is a fallback for
   one case only: you need Gazebo Classic or ROS 2 Humble for another
   course. The two Gazebo versions cannot be installed on the same
   system.

.. warning::

   **Keep NumPy below version 2.** ROS 2 Jazzy's packages are built on
   Ubuntu 24.04 against its ``python3-numpy`` package, NumPy 1.26.4.
   The NumPy documentation says that packages built against NumPy 1.x
   "will not work with NumPy 2.0"
   (`Depending on NumPy <https://numpy.org/doc/stable/dev/depending_on_numpy.html>`_).
   With NumPy 2.5.4 in the course environment, importing Ubuntu's
   OpenCV fails with ``ImportError: numpy.core.multiarray failed to
   import`` (measured on Ubuntu 24.04 with ROS 2 Jazzy, October 2026).
   The course ``pyproject.toml`` pins ``numpy<2`` for this reason.

.. note::

   Install ROS 2 Jazzy with the official guide, `Ubuntu (deb packages) <https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html>`__, before Lecture 9. In Lecture 9 you then learn how to source ROS 2 in every terminal ("Sourcing Sets Up a Terminal for ROS 2"), set the discovery range and your domain ("Discovery: Nodes on the Same Domain Find Each Other"), and build a workspace ("A Workspace Is a Folder with Your Packages in src").

.. _setup-rosbot:

The ROSbot Simulation (Lecture 12)
==================================

In Lecture 12 we drive a simulated Husarion ROSbot in Gazebo Harmonic. The robot
has no apt package. Its packages are the folder ``rosbot_sim`` of the course
ROS repository, ``enpm605-spring-2027-ros``, and the lecture's launch file
starts them. You get the repository, install what it needs, build it, and
launch the arena.

.. rubric:: Before Lecture 12

1. Install the Gazebo packages for ROS 2 (Gazebo Harmonic, from the guide in
   the table above):

   .. code-block:: bash

      sudo apt install ros-jazzy-ros-gz

2. Get the course repository. If you cloned it in Lecture 9, you have it:
   run ``git pull`` in ``~/ros_ws/src/enpm605-spring-2027-ros`` to get
   ``lecture12/`` and ``rosbot_sim/``. If not, clone it into the ``src``
   folder of a workspace:

   .. code-block:: bash

      mkdir -p ~/ros_ws/src
      cd ~/ros_ws/src
      git clone https://github.com/rubixcubic/enpm605-spring-2027-ros.git

3. Install the dependencies of every package in the workspace:

   .. code-block:: bash

      cd ~/ros_ws
      rosdep install --from-paths src --ignore-src

   ``rosdep`` reads each package's ``package.xml`` and installs what your
   machine does not have yet, for example ``robot_localization``, the
   package of the robot's EKF.

4. Build the workspace and source it:

   .. code-block:: bash

      colcon build --symlink-install
      source install/setup.bash

5. Launch the arena of Lecture 12:

   .. code-block:: bash

      ros2 launch competition_motion arena_launch.py

   It starts Gazebo with the ROSbot, and RViz2. The launch arguments
   ``gui:=false`` and ``rviz:=false`` leave out the Gazebo window and RViz2.

Source ``install/setup.bash`` in every terminal that runs a Lecture 12
program. ``rosbot_sim`` is third-party code (Husarion's ``rosbot_ros``, with
ENPM702's changes and one change of ours); its ``README.md`` lists them.

.. _setup-nav2:

Nav2 and SLAM Toolbox (Lecture 13)
==================================

In Lecture 13 we build a map with SLAM Toolbox and navigate on it with Nav2.
Both are apt packages. Install them before the lecture, so that we do not
wait for the download in class.

.. rubric:: Before Lecture 13

1. Install the packages:

   .. code-block:: bash

      sudo apt install ros-jazzy-navigation2 ros-jazzy-nav2-bringup \
          ros-jazzy-slam-toolbox

2. Check that ROS 2 finds them, in a terminal where ROS 2 is sourced:

   .. code-block:: bash

      ros2 pkg prefix nav2_bringup
      ros2 pkg prefix slam_toolbox

   .. code-block:: text

      /opt/ros/jazzy
      /opt/ros/jazzy

   ``Package not found`` means that a package is missing: run step 1 again.

``ros-jazzy-nav2-bringup`` also installs ``ros-jazzy-nav2-minimal-tb3-sim``.
The sandbox of Lecture 13 takes its walls and pillars from that package.

You may have these packages already. ``rosdep install`` (step 3 of the
ROSbot setup above) installs what ``lecture13/`` needs when that folder is
in your workspace. Step 2 tells you.
