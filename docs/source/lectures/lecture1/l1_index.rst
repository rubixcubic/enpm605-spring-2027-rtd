====================================================
L1: Course Introduction and How Python Works
====================================================

Overview
--------

In this lecture we introduce the course and check the setup you did with
the :doc:`pre-read </preread/index>`. We show how CPython runs a
program, from source code to bytecode, and end with Python variables:
names, objects, identity, and mutability. The tools you use all
semester (VS Code, uv, Ruff, Git and GitHub) are in the pre-read, not
in the lecture.


.. admonition:: Learning Objectives
   :class: learning-objectives

   By the end of this lecture, you will be able to:

   - Describe the course structure, grading, schedule, and policies.
   - Run the setup check, ``verify_setup.py``, and read its result.
   - Explain how CPython runs a program: source, bytecode, virtual
     machine.
   - Create variables and explain names, objects, identity, and
     mutability.


.. toctree::
   :hidden:
   :maxdepth: 2
   :titlesonly:

   l1_lecture
   l1_exercises
   l1_quiz
   l1_references

Next Steps
----------

- In the next lecture (**Feb 9**), we will cover
  :doc:`L2: Python Fundamentals, Part I </lectures/lecture2/l2_index>`.
- **Pre-work:**

  - If the setup check failed in class, fix your setup with the
    :doc:`pre-read </preread/python-tools>`:
    ``uv run lecture1/verify_setup.py`` must pass 5 of 5.
  - Complete the Lecture 1 :doc:`Python exercises <l1_exercises>` and
    :doc:`self-check quiz <l1_quiz>`.
  - Read the `Python Tutorial <https://docs.python.org/3.12/tutorial/>`_,
    Sections 3, 4, and 5.
  - Read the :doc:`Memory reading </reading_material/memory/mem_index>`.
    The lectures refer to it throughout the course.
