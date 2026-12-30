====================================================
L7: Object-Oriented Programming, Part I
====================================================

Overview
--------

In this lecture we introduce object-oriented programming, with a robotics
competition as the running example. We start with what a class does
that a dictionary and functions cannot, then take the competition
through the design phase: requirements, business rules, nouns and verbs,
a UML class box, and one module per class. In the implementation phase
we write the ``Robot`` class: the ``class`` statement, ``__init__`` and
``self``, methods, and instance and class attributes, with where Python
looks for an attribute. Dunder methods give objects their text, ``==``
and ``<``, arithmetic, and ``len()``, ``in``, and ``for``. We end
the lecture with abstraction and encapsulation: raising and handling
exceptions, non-public names, and properties that check every change,
as in the fields of a ROS 2 message. **Quiz 2** takes the first 20
minutes of this class.


.. admonition:: Learning Objectives
   :class: learning-objectives

   By the end of this lecture, you will be able to:

   - Explain what object-oriented programming is, and when a class helps
     more than a dictionary and functions.
   - Go from a problem description to a design: requirements, business
     rules, nouns and verbs, and a UML class box.
   - Write a class with ``__init__`` and methods; make objects; explain
     what ``self`` refers to.
   - Tell instance attributes from class attributes, and say where
     Python looks for an attribute.
   - Write dunder methods for printing, comparing, arithmetic, and
     ``len()``, ``in``, and ``for``.
   - Raise an exception for a bad value, and handle one with ``try`` and
     ``except``.
   - Use abstraction and encapsulation: non-public names, and properties
     that check every change.


.. toctree::
   :hidden:
   :maxdepth: 2
   :titlesonly:

   l7_lecture
   l7_exercises
   l7_quiz
   l7_references

Next Steps
----------

- In the next lecture (**Mar 30**), we will cover
  :doc:`L8: Object-Oriented Programming, Part II </lectures/lecture8/l8_index>`.
- **Assignment 2** is due on **Mar 30**
  (:doc:`Assignments </assignments/index>`). AI tools are not permitted
  for it.
- **Pre-work:**

  - Run every program in ``lecture7/``, change its values, and predict
    each output before you run it.
  - Complete the Lecture 7 :doc:`Python exercises <l7_exercises>`,
    Exercise 4 included, and the :doc:`self-check quiz <l7_quiz>`.
  - If you skipped them, read the
    :doc:`Memory reading </reading_material/memory/mem_index>`'s "Names
    and Objects", "Names Live in Namespaces", and "Call Frames", which
    we used in this lecture.
