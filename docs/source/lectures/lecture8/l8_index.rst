====================================================
L8: Object-Oriented Programming, Part II
====================================================

Overview
--------

In this lecture we continue Lecture 7's robotics competition. We start with
decorators, after Lecture 5: ``@property``, written without the ``@``
line, a decorator that takes an argument, and the decorators of this
course in one table. Class methods and static methods and data classes write
classes with less code: the competition's ``Task`` and ``Sensor`` become
frozen data classes that check their fields. ``__slots__`` fixes the
attribute names of an object and makes it smaller. The
second half has classes working
together: composition, aggregation, and association in a ``Team``;
inheritance with ``super()``, overriding, and the method resolution
order in ``Scout`` and ``Hauler``; polymorphism and duck typing;
abstract base classes; and protocols checked with mypy. A ROS 2 node, a
subclass of ``rclpy``'s ``Node``, links the lecture to Lecture 9.
**Assignment 2** is due on Mar 30, the day of this class.


.. admonition:: Learning Objectives
   :class: learning-objectives

   By the end of this lecture, you will be able to:

   - Explain what ``@property`` does without the ``@`` line, and read a
     decorator that takes an argument.
   - Write class methods and static methods, and say what each one
     receives.
   - Write data classes, check their fields in ``__post_init__``, and
     freeze them; limit an object's attributes with ``__slots__``.
   - Tell association, aggregation, and composition apart, in code and
     in a UML diagram.
   - Write subclasses with ``super()``, replace methods and class
     attributes, and read the method resolution order.
   - Use polymorphism and duck typing, and require methods with an
     abstract base class.
   - Describe what a caller needs with a protocol, and check it with
     mypy.


.. toctree::
   :hidden:
   :maxdepth: 2
   :titlesonly:

   l8_lecture
   l8_exercises
   l8_quiz
   l8_references

Next Steps
----------

- In the next lecture (**Apr 6**), we will cover
  :doc:`L9: ROS 2 Foundations </lectures/lecture9/l9_index>`.
- **Quiz 3** takes the first 20 minutes of the next class (**Apr 6**):
  closed notes, no slides, and no software to test code.
- **Team Project 1** is posted on **Apr 6**
  (:doc:`Assignments </assignments/index>`). For it, an AI tool may
  explain a concept or an error, but it may not write code that you
  submit.
- **Pre-work:**

  - Run every program in ``lecture8/``, change its values, and predict
    each output before you run it.
  - Complete the Lecture 8 :doc:`Python exercises <l8_exercises>`,
    Exercise 3 included, and the :doc:`self-check quiz <l8_quiz>`.
  - Install ROS 2 Jazzy before the next class, as the
    :doc:`ROS 2 setup page </setup/ros_setup>` says: in Lecture 9 we run ROS 2
    from its first section.
  - If you skipped them, read the
    :doc:`Memory reading </reading_material/memory/mem_index>`'s "Names
    and Objects" and "Names Live in Namespaces", which we used in this lecture.
