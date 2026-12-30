ENPM605: Python Applications for Robotics
==========================================

Course Description
------------------
In ENPM605 you learn Python programming through robotics applications. The
first half of the course is the Python language: its core types,
functions, object-oriented programming, and NumPy for the math robots
need. In the second half you use Python to program mobile robots with ROS 2,
in simulation with Gazebo.

We end the course with navigation and behavior trees, which the Final
Project uses.

Key topics covered include:

- Python development in VS Code, with uv and Ruff
- Python fundamentals: types, operators, control flow, and collections
- Functions: arguments, scopes, type hints, closures, decorators, and
  callbacks
- NumPy and Matplotlib for robotics math and plots, and data files
- Object-oriented programming: classes, exceptions, inheritance, data
  classes, protocols, and tests
- ROS 2 Jazzy: nodes, topics, launch files, executors, parameters,
  services, and actions
- Coordinate frames, TF2, and mobile robot control in Gazebo Harmonic
- Mapping and navigation with SLAM Toolbox and Nav2
- Lifecycle nodes, and behavior trees for the Final Project

Prerequisites
-------------
You must already use Git and GitHub well: clone, branch, commit, push and pull,
resolve a merge conflict, and open and review a pull request. The course does
not teach them.

You work in a Linux terminal. You should at least know these shell commands:
``ls``, ``pwd``, ``cd``, ``mv``, ``mkdir``, ``rm``, ``source``, ``touch``,
``man``, and ``grep``.

You do not need earlier experience with Python, ROS, or robotics. You learn
them in the lectures.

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
- Raise and handle exceptions, read and write data files, and test a
  class with pytest.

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
