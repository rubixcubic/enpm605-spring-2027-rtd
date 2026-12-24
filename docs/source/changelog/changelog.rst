====================================================
Changelog
====================================================

All notable changes to the ENPM605 Spring 2027 course documentation are recorded here.


.. dropdown:: v1.3.0: Lecture 1 as an Animated Deck (2026-12-23)
   :icon: tag
   :class-container: sd-border-success
   :open:

   - Lecture 1 is posted as an animated slide deck that opens in the browser:
     the Lecture column of the Lectures page links it.
   - The deck holds the course introduction, the setup check, how Python
     runs a program, and variables. Its Run buttons print the outputs of
     the course code.
   - Eight "Your turn" slides are class exercises: you predict an output,
     write a line or find a bug before the answer shows. Their programs are
     in ``lecture1/inclass`` of the course code.
   - **New: Pre-Read.** Two pages to read before Lecture 1:
     :doc:`Python Tools </preread/python-tools>` (VS Code, ``pip`` and
     virtual environments, uv, running and debugging, Ruff, the setup
     check) and the :doc:`Git and GitHub Refresher </preread/git-github>`.
     Lecture 1 no longer installs or explains the tools.
   - Lecture 1 is now named "Course Introduction and How Python Works".
   - The P key opens a window with what the instructor says on each slide.
   - **AI tools:** the rule for the team projects and the final project
     changed. An AI tool may explain a concept, an error message or a
     piece of syntax. It may not write code that you submit, and any
     team member may be asked to explain any part of the submission.
     AI tools stay not permitted for the individual assignments.
   - **Lectures are decks.** Each lecture is an animated deck, linked from
     the Lectures page when the lecture is given. The site has no separate
     lecture, quiz or references pages. Each lecture keeps its exercises
     page, and the glossary shows the terms of the posted lectures.
   - **Syllabus.** Peer review uses a form with five criteria and a peer
     factor. The Final Project is due on May 11, 2027. Participation is
     earned through the off-class exercises.
   - Lecture 13 is Behavior Trees. Lecture 14 is ROS 2 Bags and AI in the
     Robot Stack.


.. dropdown:: v1.2.1: Git and GitHub Are Prerequisites (2026-10-20)
   :icon: tag
   :class-container: sd-border-success

   - The home page lists Git and GitHub under Prerequisites: clone, branch,
     commit, push and pull, resolve a merge conflict, and open and review a
     pull request. The course does not teach them, so the first learning
     outcome no longer names Git.


.. dropdown:: v1.2.0: Lecture 2 (2026-10-12)
   :icon: tag
   :class-container: sd-border-success

   **Lecture 2**

   - New pages from the L2 deck: lecture, Python exercises, quiz, and
     references. Every program output on them comes from running the
     course code.
   - The lecture covers the ``match`` statement, as the planned topics
     said.
   - The packages section matches the course environment: Python finds
     a package next to the program, in ``.venv``, or through
     ``PYTHONPATH``, which is how ROS 2 makes ``rclpy`` importable.
   - Two new SVG figures: string indices and slicing.
   - The glossary gains eleven Lecture 2 terms.


.. dropdown:: v1.1.0: Lecture 1 and Setup with uv (2026-10-12)
   :icon: tag
   :class-container: sd-border-success

   **Lecture 1**

   - New pages from the L1 deck: lecture, Python exercises, quiz, and
     references. Every program output on them comes from running the
     course code.
   - The glossary gains ten Lecture 1 terms.

   **Setup**

   - The setup pages now describe a native install with uv and Ruff.
     They said course code runs inside Docker containers, which was
     wrong: Docker is only a fallback for students who need Gazebo
     Classic or ROS 2 Humble for another course.
   - The ROS 2 page states the measured NumPy 2 error and the
     ``numpy<2`` pin.

   **Syllabus**

   - New Quizzes and Peer Reviews policy cards.

   **Reading Material**

   - New section, with its first module, **Memory**: where a running
     Python program keeps its data. Reading, exercises, quiz, and
     references; every output comes from running the course code.
     Lecture 1 links to it.

   **Figures**

   - The Lecture 1 diagrams are redrawn as SVG in the names-and-objects
     style the Memory reading uses. The pipeline diagram no longer says
     the interpreter executes "line by line": it executes bytecode,
     instruction by instruction.


.. dropdown:: v1.0.0: Original Version (2026-10-11)
   :icon: tag
   :class-container: sd-border-success

   Initial release of the ENPM605 Spring 2027 course documentation.

   - Course structure: 14 lectures (7 Python, 7 ROS 2), 2 individual
     assignments, 2 team projects, a final project, and 5 quizzes.
   - Syllabus with the 15-week schedule, February 2 to May 11, 2027,
     with Spring Break on March 16.
   - Setup pages for Ubuntu 24.04, VS Code with Docker, and ROS 2 Jazzy
     with Gazebo Harmonic.
   - A page for each lecture with its date and planned topics.
