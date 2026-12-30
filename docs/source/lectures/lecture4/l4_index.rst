====================================================
L4: Functions, Part I
====================================================

Overview
--------

This lecture is the first of two on functions. We start with ``def``,
``return``, and what a call does with a frame, then cover names and
docstrings, and ``pass`` and ``...`` as the body of a function you have
not written yet. We cover every kind of argument, where Python looks
for a name, and what a call can do to the caller's objects. We add type
hints checked with mypy, and recursion over a tree of coordinate frames.
We end with one program that uses all of these: a patrol report for
three robots. The examples come from robots: lidar scans, drive times,
battery levels, waypoints, and coordinate frames. We continue in Lecture 5
with functions as values. **Quiz 1** takes the first 20 minutes of this
class.


.. admonition:: Learning Objectives
   :class: learning-objectives

   By the end of this lecture, you will be able to:

   - Define and call functions, return one value or several, and write
     docstrings.
   - Pass positional, keyword, and default arguments, and collect extra
     ones with ``*args`` and ``**kwargs``.
   - Explain where Python looks for a name (LEGB), and when ``global``
     and ``nonlocal`` are needed.
   - Predict what a call does to the caller's objects
     (pass-by-assignment).
   - Add type hints, and check them with a type checker.
   - Write recursive functions with a base case.
   - Use all of these together in one program: a patrol report for three
     robots.


.. toctree::
   :hidden:
   :maxdepth: 2
   :titlesonly:

   l4_lecture
   l4_exercises
   l4_quiz
   l4_references

Next Steps
----------

- In the next lecture (**Mar 2**), we will cover
  :doc:`L5: Functions, Part II </lectures/lecture5/l5_index>`.
- **Assignment 1** is due on **Mar 2**
  (:doc:`Assignments </assignments/index>`). AI tools are not permitted
  for it.
- **Pre-work:**

  - Run every program in ``lecture4/``, change its values, and predict
    each output before you run it.
  - Complete the Lecture 4 :doc:`Python exercises <l4_exercises>`,
    Exercise 5 included, and the :doc:`self-check quiz <l4_quiz>`.
