====================================================
Changelog
====================================================

All notable changes to the ENPM605 Spring 2027 course documentation are recorded here.


.. dropdown:: v1.4.1: The Pre-Read, Checked on a New Ubuntu (2026-12-29)
   :icon: tag
   :class-container: sd-border-success
   :open:

   - The steps of the :doc:`pre-read </preread/index>` and of the
     :doc:`Python setup page </setup/python_setup>` were run on a new
     Ubuntu 24.04, from the first command to the setup check. What that
     run found missing is now on the pages.
   - :doc:`Ubuntu </setup/ubuntu_setup>` has a new section, "After You
     Install Ubuntu": check the release, update the system, and install
     Git and curl. A new Ubuntu 24.04 has neither, and the Python setup
     needs both. The page also says what "installed natively" means,
     and that a virtual machine and WSL are not supported.
   - :doc:`Python setup </setup/python_setup>`, Step 2, now gives the
     ``git clone`` command of the course repository. Step 4 says what to
     do when ``pip`` is not installed.
   - :doc:`Python Tools </preread/python-tools>` shows the course's
     ``pyproject.toml`` as it is now (with Matplotlib), and says what
     ``python3 -m pip`` prints on an Ubuntu that has no ``pip``.
   - ROS 2 is needed from Lecture 9, which is on **April 6**. The Setup
     and ROS 2 pages still gave March 30, the date before the plan of
     v1.4.0.
   - Five lecture numbers that the plan of v1.4.0 had left unchanged are
     corrected, on the Lecture 9 overview, the Lecture 10 exercises and
     lecture pages, and the Lecture 11 lecture page.


.. dropdown:: v1.4.0: Two Lectures on Functions, and a Plan That Ends with Behavior Trees (2026-12-26)
   :icon: tag
   :class-container: sd-border-success

   - **Functions are two lectures.** Lecture 4 is Functions, Part I
     (defining, arguments, scopes, pass-by-assignment, type hints,
     recursion). Lecture 5 is Functions, Part II (functions as values,
     lambdas, closures, decorators, callbacks and ``functools.partial``).
     Decorators moved there from Object-Oriented Programming, Part II.
   - **Every later lecture has a new number and a new date.** NumPy and
     Matplotlib is Lecture 6 (March 9), the two lectures on
     object-oriented programming are Lectures 7 and 8, ROS 2 starts with
     Lecture 9 (April 6), and the last lecture, Lecture 14 (May 11), is
     Behavior Trees. The :doc:`schedule </lectures/index>` and the
     :doc:`syllabus </syllabus/syllabus>` have the dates. The exercises
     and quiz pages moved with their lectures, so their addresses changed
     (for example ``lectures/lecture6/l6_exercises.html`` for NumPy).
   - **The lecture "ROS 2 Bags and AI in the Robot Stack" left the plan.**
   - **Deliverables moved with their lectures.** Assignment 2 is posted
     March 9 and due March 30. Team Project 1: April 6 to April 20. Team
     Project 2: April 20 to May 4. The Final Project is posted May 4 and
     due **Tuesday, May 18**, one week after the last lecture. Quizzes 2
     to 5 are on March 23, April 6, April 27 and May 11. Assignment 1 and
     Quiz 1 keep their dates.
   - Lecture 6 (NumPy and Matplotlib) ends with a new section, "Reading
     and Writing Files": paths with ``pathlib``, ``with open``, a JSON file
     into a dictionary, and a CSV file into an array, on a ROSbot's
     recorded patrol. The section "Installing NumPy next to ROS 2" left
     the lecture: it is now
     :ref:`NumPy and Matplotlib next to ROS 2 <setup-numpy-ros>` on the
     Python setup page. Its self-check quiz has four questions on files.
   - Lecture 7 (Object-Oriented Programming, Part I) has a new section,
     "Exceptions": reading a traceback, ``raise``, ``try`` and ``except``,
     two ``except`` clauses, ``else`` and ``finally``, and an exception
     class of your own. Its self-check quiz has three questions on it.
   - Lecture 8 (Object-Oriented Programming, Part II) ends with a new
     section, "Testing": ``assert``, a pytest file, ``pytest.approx`` and a
     test of a class. It no longer covers ``__slots__``: that section, with
     an optional exercise, is the box "More detail: slots" on the
     :doc:`Lecture 8 exercises page </lectures/lecture8/l8_exercises>`.
     Its exercises are renumbered, and its self-check quiz has four
     questions on testing.
   - Lecture 13 (Mapping and Navigation) has its exercises page and its
     self-check quiz, written for the Husarion ROSbot.
   - The robots of the Python examples of Lectures 2 to 5 are named
     ``rosbot_01``, ``rosbot_02`` and ``rosbot_03``, in the programs of
     the course repository too.
   - Lecture 1's deck: "What you will learn" has four steps, and the two
     calendars follow the new plan.
   - The entries below use the lecture numbers of their own date: until
     this version, NumPy was Lecture 5 and ROS 2 started with Lecture 8.


.. dropdown:: v1.3.1: Lecture 11 Uses the Husarion ROSbot (2026-12-24)
   :icon: tag
   :class-container: sd-border-success

   - Lecture 11 drives a simulated Husarion ROSbot, the robot of the final
     project, instead of the TurtleBot3. Its programs, outputs, exercises
     and quiz use the ROSbot's topics (``/cmd_vel`` takes a
     ``TwistStamped``; the odometry is ``/odometry/filtered``) and frames
     (``base_link``, ``laser``).
   - Three results changed. The robot stops 0.5 s after the last command.
     Its controller treats the four wheels as two sides, with L = 0.186 m
     times 1.36. Its odometry comes from an EKF with an IMU: wheel-only
     odometry drifts (42 cm and 61 degrees in 19 s of circle), the EKF
     stays within 0.8 cm.
   - New setup step: :ref:`The ROSbot Simulation <setup-rosbot>` on the ROS 2
     page. The robot's packages are the folder ``rosbot_sim`` of the course
     ROS repository.
   - The Lecture 10 pre-work points to that step.
   - Lecture 1's deck: "What you will learn" is five steps, with one slide
     for each step. The slides on the course structure, the final project
     and the stages of the pipeline have a new layout. The slide on other
     Python implementations left the deck: its content is the box "More
     detail: other Python implementations" of the
     :doc:`Python Tools pre-read </preread/python-tools>`.
   - Code style: the code you submit for an assignment is checked against
     PEP 8. The :doc:`syllabus </syllabus/syllabus>`, the
     :doc:`Assignments page </assignments/index>` and the syllabus PDF now
     say so.
   - Quizzes: each quiz opens with an honor pledge. The
     :doc:`syllabus </syllabus/syllabus>` and the syllabus PDF say what it
     covers, and Lecture 1's deck has a slide on it.
   - A deck has a "Course site" button, in the bar at its top right: it
     opens the schedule of lectures.
   - A lecture's page is its deck: ``lectures/lectureN/lN_lecture.html``
     opens the deck of Lecture N. For a lecture whose deck is not posted
     yet, the page says so and links the schedule.
   - The left bar of the Lectures pages has one row for each lecture, with
     its deck, its exercises and its self-check quiz. A grey word there is
     not posted yet. The quiz pages of Lectures 1 to 11 are back on the
     site: a self-check quiz is practice, and it is not graded.
   - The robots in the exercises of Lectures 2 to 4 and in Question 9 of
     Lecture 3's quiz have ROSbot names (``rosbot_01``,
     ``"Husarion ROSbot"``). In Lecture 3's Exercise 1, the count of the
     letter ``o`` is now 2.
   - Lecture 1's deck opens in the Navy theme. The T key still goes through
     the other themes.

.. dropdown:: v1.3.0: Lecture 1 as an Animated Deck (2026-12-23)
   :icon: tag
   :class-container: sd-border-success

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
