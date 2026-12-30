====================================================
L5: Functions, Part II
====================================================

Overview
--------

This lecture is the second of two on functions. We start with three
programming styles for one task, pure functions, and immutability, then
treat a function as a value: you pass it, store it, and return it, as
with key functions, ``map()``, and ``filter()``. A lambda writes a short
function in place, and a closure keeps the names of the call that made
it. A decorator wraps your function in a closure: it takes a function
and returns a new one, fits any function with ``*args``, ``**kwargs``,
and ``functools.wraps``, and can take an argument of its own. Callbacks,
the pattern ROS 2 uses for subscriptions and timers, and
``functools.partial`` come next. We end the lecture with one pipeline that
uses all of these. The examples come from robots: lidar scans, drive
times, battery levels, waypoints, and topics. **Assignment 1** is due on
Mar 2, the day of this class.


.. admonition:: Learning Objectives
   :class: learning-objectives

   By the end of this lecture, you will be able to:

   - Use functions as values: pass, store, and return a function, and
     use key functions, ``map()``, and ``filter()``.
   - Write lambda functions, and explain what a closure keeps.
   - Write a decorator that fits any function with ``*args``,
     ``**kwargs``, and ``functools.wraps``, and one that takes an
     argument.
   - Write callbacks, and fill in some arguments with
     ``functools.partial``.
   - Use all of these together in one pipeline.


.. toctree::
   :hidden:
   :maxdepth: 2
   :titlesonly:

   l5_lecture
   l5_exercises
   l5_quiz
   l5_references

Next Steps
----------

- In the next lecture (**Mar 9**), we will cover
  :doc:`L6: NumPy and Matplotlib for Robotics </lectures/lecture6/l6_index>`.
- **Assignment 2** is posted on **Mar 9**
  (:doc:`Assignments </assignments/index>`). AI tools are not permitted
  for the individual assignments.
- **Pre-work:**

  - Run every program in ``lecture5/``, change its values, and predict
    each output before you run it.
  - Complete the Lecture 5 :doc:`Python exercises <l5_exercises>`: all
    four are done in class. Then take the :doc:`self-check quiz
    <l5_quiz>`.
  - Read the :doc:`Memory reading </reading_material/memory/mem_index>`,
    "Measuring Memory": a list of floats against a NumPy array.
    In Lecture 6 we build on it.
