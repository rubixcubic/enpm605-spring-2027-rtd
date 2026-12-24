ENPM605: Python Applications for Robotics
==========================================

Course Description
------------------
ENPM605 teaches Python programming through robotics applications. The
first half of the course covers the Python language: its core types,
functions, object-oriented programming, and NumPy for the math robots
need. The second half uses Python to program mobile robots with ROS 2,
in simulation with Gazebo.

The course ends with navigation, behavior trees, and a look at how
learned models (vision models and large language models) fit into a
ROS 2 system.

Key topics covered include:

- Python development in VS Code, with uv and Ruff
- Python fundamentals: types, operators, control flow, and collections
- Functions: arguments, scopes, type hints, closures, and callbacks
- NumPy and Matplotlib for robotics math and plots
- Object-oriented programming: classes, inheritance, data classes, and protocols
- ROS 2 Jazzy: nodes, topics, launch files, executors, parameters,
  services, and actions
- Coordinate frames, TF2, and mobile robot control in Gazebo Harmonic
- Mapping and navigation with SLAM Toolbox and Nav2
- Behavior trees, lifecycle nodes, and ROS 2 bags
- Learned models in a robot system: perception and language commands

Prerequisites
-------------
You must already use Git and GitHub well: clone, branch, commit, push and pull,
resolve a merge conflict, and open and review a pull request. The course does
not teach them.

You work in a Linux terminal. You should at least know these shell commands:
``ls``, ``pwd``, ``cd``, ``mv``, ``mkdir``, ``rm``, ``source``, ``touch``,
``man``, and ``grep``.

You do not need earlier experience with Python, ROS, or robotics. The lectures
teach them.

Before Lecture 1
-----------------

.. grid:: 1
   :gutter: 3

   .. grid-item-card:: Pre-Read
      :class-card: sd-border-secondary

      Two pages to read *before* Lecture 1: the Python tools (VS Code, uv,
      Ruff, and a setup check) and a Git and GitHub refresher. See
      :doc:`Pre-Read Material </preread/index>`.

Learning Outcomes
-----------------
After successfully completing this course, you will be able to:

- Set up and use a Python development environment (VS Code, uv, Ruff).
- Write correct, readable Python programs with type hints.
- Use NumPy arrays to work with sensor data, poses, and transforms.
- Design object-oriented programs with classes, inheritance, and protocols.
- Build ROS 2 applications in Python with topics, services, actions,
  parameters, and launch files.
- Control a mobile robot in simulation, and use TF2 to reason about
  coordinate frames.
- Map an environment and navigate it with Nav2 and behavior trees.
- Explain where learned models fit in a robot system, and check their
  outputs before the robot acts on them.

.. toctree::
   :hidden:
   :maxdepth: 3
   :titlesonly:

   syllabus/syllabus
   setup/setup
   preread/index
   lectures/index
   assignments/index
   glossary/glossary
   reading_material/index
   changelog/changelog
