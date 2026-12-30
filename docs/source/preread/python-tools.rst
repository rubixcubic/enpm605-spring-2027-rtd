====================================================
Python Tools
====================================================

.. admonition:: Read this before Lecture 1
   :class: important

   This page is **pre-read material**, not lecture content. It explains the
   tools you use to write and run Python in this course: the shell commands
   the course expects, VS Code, packages and ``pip``, virtual environments,
   uv, Ruff, and a script that checks your setup.

   The installation commands are on the
   :doc:`Python setup page </setup/python_setup>`. This page explains what
   they do and why, and links each one.

   We do not teach these tools in Lecture 1. We start with the course
   introduction, then how Python works, then variables. During the course
   introduction, we run the setup check together (the section
   "The Setup Check" below), so finish the setup before you come.

.. contents:: On this page
   :local:
   :depth: 1


Ubuntu and the Shell
--------------------

The course uses **Ubuntu 24.04 LTS (Noble Numbat)**, installed natively on
your own laptop. The :doc:`Ubuntu page </setup/ubuntu_setup>` links the
installation guide, and the :doc:`Setup page </setup/setup>` lists the
minimum hardware: an Intel i5 or equivalent with 4 or more cores, 16 GB of
RAM (32 GB recommended), and 50 GB of free storage. After the
installation, run the commands of the Ubuntu page's section "After You
Install Ubuntu": they update the system and install Git and curl, which a
new Ubuntu does not have.

.. note::

   Install everything natively on Ubuntu 24.04. Docker is a fallback for
   one case only: you need Gazebo Classic or ROS 2 Humble for another
   course. The two Gazebo versions cannot be installed on the same
   system.

You type commands in a terminal every week. The course assumes you know at
least these ten:

.. list-table::
   :header-rows: 1
   :widths: 20 80
   :class: compact-table

   * - Command
     - What it does
   * - ``ls``
     - Lists the files of a folder.
   * - ``pwd``
     - Prints the folder you are in.
   * - ``cd``
     - Changes the folder you are in.
   * - ``mv``
     - Moves a file, or renames it.
   * - ``mkdir``
     - Makes a new folder.
   * - ``rm``
     - Deletes a file. There is no trash to get it back from.
   * - ``source``
     - Runs the commands of a file in the terminal you are typing in.
   * - ``touch``
     - Creates an empty file.
   * - ``man``
     - Shows the manual page of a command.
   * - ``grep``
     - Finds the lines of a file that contain a text.

The software of the course:

.. list-table::
   :header-rows: 1
   :widths: 30 70
   :class: compact-table

   * - Software
     - Role
   * - Ubuntu 24.04 LTS (Noble Numbat)
     - The operating system
   * - Visual Studio Code
     - The editor
   * - uv
     - Creates the course virtual environment and installs Python packages
   * - ROS 2 Jazzy Jalisco and Gazebo Harmonic
     - Needed from Lecture 9, so you have until then to install them
       (:doc:`ROS 2 setup </setup/ros_setup>`)


VS Code and Its Two Extensions
------------------------------

**Visual Studio Code** (VS Code) is the editor of the course. It is free and
light, and it is the same on every platform. The
:doc:`Python setup page </setup/python_setup>` links its install guide
(Required Software).

Add two extensions (VS Code Extensions on the same page):

- **Python** (Microsoft): makes the editor understand Python.
- **Ruff** (Astral Software): connects the editor to Ruff, for linting and
  formatting while you type. The sections below explain Ruff.

Then open the course repository from its root folder, in a terminal:

.. code-block:: bash

   code .

The dot means "this folder". VS Code opens with the whole repository. That
folder is your **workspace**, and VS Code stores the settings of a workspace
in ``.vscode/settings.json``. Open the repository this way every time: it is
how the editor finds the environment you build below.


Packages and pip
----------------

A **package** is Python code that someone else wrote, which you install and
then ``import``: NumPy, Ruff, and pytest are packages. ``pip`` is Python's standard tool for
installing packages.

Ubuntu's Python 3.12 runs parts of Ubuntu itself, so Ubuntu refuses to let
``pip`` install into it:

.. code-block:: bash

   python3 -m pip install requests

A new Ubuntu 24.04 does not have ``pip`` at all, and prints
``/usr/bin/python3: No module named pip``. On a laptop that has Ubuntu's
package ``python3-pip``, the same command prints:

.. code-block:: text

   error: externally-managed-environment

   × This environment is externally managed
   ╰─> To install Python packages system-wide, try apt install
       python3-xyz, where xyz is the package you are trying to
       install.

       If you wish to install a non-Debian-packaged Python package,
       create a virtual environment using python3 -m venv path/to/venv.
       Then use path/to/venv/bin/python and path/to/venv/bin/pip. Make
       sure you have python3-full installed.

       If you wish to install a non-Debian packaged Python application,
       it may be easiest to use pipx install xyz, which will manage a
       virtual environment for you. Make sure you have pipx installed.

       See /usr/share/doc/python3.12/README.venv for more information.

   note: If you believe this is a mistake, please contact your Python installation or OS distribution provider. You can override this, at the risk of breaking your Python installation or OS, by passing --break-system-packages.
   hint: See PEP 668 for the detailed specification.

The message says to use a virtual environment.


Virtual Environments
--------------------

A **virtual environment** is a folder, here ``.venv``, with its own Python
packages, separate from Ubuntu's. Installing into ``.venv`` does not change
Ubuntu's Python, so Ubuntu allows it, and each project gets the versions it
needs.

With the option ``--system-site-packages``, ``.venv`` can also use Ubuntu's
packages without changing them. Without the option, ``.venv`` sees only its
own packages. ROS 2 needs Ubuntu's packages from Lecture 9, so the course
environment uses the option.

Your laptop then has two Pythons: Ubuntu's, and the one in ``.venv``. The
**interpreter** is the Python program that runs your code. VS Code gives
help while you type (IntelliSense: it completes names and shows a function's
arguments and documentation) and runs your code only when it knows which
interpreter to use. It must use the one in ``.venv``, or it does not find
the course's packages (see :ref:`Running a Program <preread-running>`).


uv, pyproject.toml, and uv.lock
-------------------------------

**uv** is a Python package and project manager, written in Rust by Astral,
the company that makes Ruff. It replaces several tools, among them ``pip``
and ``virtualenv`` (`uv README <https://github.com/astral-sh/uv>`_). It is
the one tool the course uses to create ``.venv`` and to install packages
into it. It works with three things:

1. ``pyproject.toml`` lists what the project needs, in general terms.
2. ``uv.lock``, kept in the repository, records the exact version of every
   package (NumPy 1.26.4).
3. ``.venv`` receives those versions when you run ``uv sync``, so every
   student gets the same ones and your outputs match the slides.

``uv run`` runs a command with the Python in ``.venv``.

You install uv in one pinned version, 0.13.0, the one used to record the
course outputs (Step 1 on the :doc:`Python setup page </setup/python_setup>`).
Check it:

.. code-block:: bash

   uv --version

.. code-block:: text

   uv 0.13.0 (x86_64-unknown-linux-gnu)

The ``pyproject.toml`` at the root of the course repository:

.. code-block:: toml
   :linenos:

   [project]
   name = "enpm605-spring-2027"
   version = "0.1.0"
   requires-python = "==3.12.*"
   dependencies = [
       "matplotlib>=3.11.2",
       "numpy<2",
   ]

   [dependency-groups]
   dev = ["pytest", "ruff"]

   [tool.uv]
   package = false

- ``requires-python`` (line 4): Python 3.12 only.
- ``dependencies`` (lines 5 to 8): what the programs need. Matplotlib
  draws the plots of Lecture 6, and NumPy stays below version 2 (the
  next section says why).
- ``dev`` (line 11): tools for writing the code. pytest runs tests.
- ``package = false`` (lines 13 and 14): the repository itself is not
  installed as a package.


The Course Environment
----------------------

You build the environment in Steps 2 to 4 of the
:doc:`Python setup page </setup/python_setup>`. We explain them in this section.

**Clone, then two commands.** Clone the course repository, go into its root
folder, and run:

.. code-block:: bash

   uv venv --python /usr/bin/python3 --system-site-packages
   uv sync

``uv venv`` creates ``.venv`` with Ubuntu's Python 3.12 and the option you
saw above. ``uv sync`` installs the packages that ``pyproject.toml`` lists,
in the versions of ``uv.lock``.

.. warning::

   Run ``uv venv`` first. If you run ``uv sync`` first, uv creates a
   ``.venv`` that cannot see Ubuntu's packages. The setup check below shows
   how this failure looks.

.. _preread-numpy:

**Why NumPy stays below version 2.** ROS 2 Jazzy's packages are built on
Ubuntu 24.04 against NumPy 1.26.4, and ``pyproject.toml`` pins ``numpy<2``.
With NumPy 2 in ``.venv``, Ubuntu's OpenCV fails to import. This is the
output of that failure, measured with NumPy 2.5.4 (the
:doc:`ROS 2 setup page </setup/ros_setup>` cites the NumPy documentation):

.. code-block:: text

   A module that was compiled using NumPy 1.x cannot be run in
   NumPy 2.5.4 as it may crash. To support both 1.x and 2.x
   versions of NumPy, modules must be compiled with NumPy 2.0.
   Some module may need to rebuild instead e.g. with 'pybind11>=2.12'.

   If you are a user of the module, the easiest solution will be to
   downgrade to 'numpy<2' or try to upgrade the affected module.
   We expect that some modules will need time to support NumPy 2.

   Traceback (most recent call last):
     File "<string>", line 1, in <module>
   ImportError: numpy.core.multiarray failed to import

The message says to downgrade to ``numpy<2``. You will be tempted to upgrade
NumPy one day. Do not, in this course.

**Packages in your home folder can hide Ubuntu's.** ``pip install --user``
puts packages in ``~/.local/lib/python3.12/site-packages``. ``.venv`` sees
that folder too, and a package there hides Ubuntu's copy of the same package.
Step 4 of the setup page checks which copy of OpenCV Python loads:

.. code-block:: bash

   uv run python -c "import cv2; print(cv2.__file__)"

.. code-block:: text

   ~/.local/lib/python3.12/site-packages/cv2/__init__.py

If it prints ``No module named 'cv2'``, skip the check: Ubuntu's OpenCV
arrives with ROS 2 in Lecture 9 (``cv_bridge`` depends on
``python3-opencv``). The output above comes from a PC where a pip copy in
``~/.local`` hides Ubuntu's. The packages pip installed there:

.. code-block:: bash

   python3 -m pip list --user

.. code-block:: text

   Package                       Version   Editable project location
   ----------------------------- --------- ---------------------------
   opencv-python                 4.12.0.88

Remove such a package by the name ``pip list`` prints (``opencv-python``,
not ``cv2``):

.. code-block:: bash

   python3 -m pip uninstall --break-system-packages opencv-python

You need ``--break-system-packages`` because Ubuntu blocks ``pip`` (the
error above). Here it removes the copy in your home folder. Run the check
again: ``cv2`` now loads from ``/usr/lib/python3/dist-packages``, or the
check prints ``No module named 'cv2'`` when Ubuntu's OpenCV is not
installed yet (it arrives in Lecture 9). If
``python3 -m pip`` prints ``No module named pip``, pip is not installed, so
there is nothing to remove.


.. dropdown:: More detail: other Python implementations

   Ubuntu's ``python3`` is CPython, the reference implementation of
   Python. The course uses it because ``rclpy`` (ROS 2's Python library)
   and NumPy are built for it. Other
   programs run Python too. Some run Python on another platform, some
   trade compatibility for speed, and one fits in a microcontroller:

   - **PyPy**: written in RPython. A just-in-time (JIT) compiler speeds
     up long-running code.
   - **Jython**: compiles to Java bytecode and runs on the Java Virtual
     Machine, with Java libraries.
   - **IronPython**: compiles to the intermediate language of .NET and
     runs on its runtime, with .NET libraries.
   - **MicroPython**: runs on microcontrollers, such as the ESP32 and the
     Raspberry Pi Pico.
   - **GraalPy**: runs on GraalVM with a JIT compiler, next to the other
     GraalVM languages.
   - **Cython**: not an interpreter. It compiles Python-like code to C
     extensions for CPython.

   .. list-table::
      :header-rows: 1
      :widths: 34 20 46

      * - Use case
        - Best choice
        - Why
      * - General development
        - CPython
        - Best compatibility and the largest set of libraries
      * - Long-running, speed matters
        - PyPy
        - JIT compilation speeds up the code that runs most
      * - Embedded systems
        - MicroPython
        - Small footprint, and access to the hardware
      * - ROS 2: this course
        - CPython
        - ``rclpy``, ROS 2's Python library, is built for it


.. _preread-running:

Running a Program
-----------------

First, tell VS Code which interpreter to use: open the **Command Palette**
(``Ctrl+Shift+P``), type **Python: Select Interpreter**, and select the
interpreter in ``.venv``.

Here is a program, ``lecture1/running_demo.py`` of the course repository:

.. code-block:: python
   :caption: lecture1/running_demo.py

   def greet(name):
       print("Hello", name)


   greet("Bob")

It defines a function, ``greet``, and calls it once. You can run it in four
ways.

.. grid:: 1 2 2 2
    :gutter: 2

    .. grid-item-card:: Run button
        :class-card: sd-border-secondary

        Click **Run Python File** (the triangle at the top right). The
        terminal shows:

        .. code-block:: text

           Hello Bob

    .. grid-item-card:: Integrated terminal
        :class-card: sd-border-secondary

        Open the terminal with ``Ctrl`` plus the backtick key and run:

        .. code-block:: bash

           uv run lecture1/running_demo.py

    .. grid-item-card:: Interactive mode (REPL)
        :class-card: sd-border-secondary

        Select lines of code and press ``Shift+Enter``. VS Code runs
        them in a Python REPL in the terminal.

    .. grid-item-card:: Debugger
        :class-card: sd-border-secondary

        Set a breakpoint (click in the gutter, or ``F9``), then press
        ``F5``. The first time, select **Python Debugger**, then
        **Python File**. Use the debug toolbar to step through the code,
        and the **Debug Console** to inspect variables.

Printing values to find a bug works, and a debugger is better. A
**debugger** stops the program at a line you choose and shows every
variable. With a breakpoint on line 2 of ``running_demo.py``, the program
stops inside ``greet("Bob")``, and the Variables view shows ``name = 'Bob'``.


Linting and Formatting with Ruff
--------------------------------

A **linter** reads your code and reports likely errors and style problems,
without running it. It changes nothing. (The word comes from ``lint``, an
early checker for C programs.) A **formatter** rewrites the layout of your
code (spaces, line breaks) without changing what it does.

Other tools do one of the two jobs: Flake8 (a lightweight linter), Pylint
(a thorough linter), Black (a formatter with little to configure) and isort
(sorts the imports). This course uses **Ruff**, which does both. The Ruff
project reports it as 10 to 100 times faster than Flake8 and Black
(`Ruff README <https://github.com/astral-sh/ruff>`_).

``uv sync`` installed Ruff into ``.venv``, because ``pyproject.toml`` lists
it as a development dependency:

.. code-block:: bash

   uv run ruff --version

.. code-block:: text

   ruff 0.17.0

.. code-block:: bash

   uv run ruff check my_script.py        # Report problems
   uv run ruff check --fix my_script.py  # Apply the safe fixes
   uv run ruff format my_script.py       # Rewrite the layout

Ruff Reports Problems
^^^^^^^^^^^^^^^^^^^^^

This program runs without an error. Read it as if a teammate had sent it to
you:

.. code-block:: python
   :caption: lecture1/linters_demo.py

   import os
   import sys
   import math


   def calculate_area(radius):
       pi = 3.14159  # Magic number
       area=pi*radius**2  # No spaces
       return area


   x = 10
   if x == True:  # Compare to True
       print("yes")

.. code-block:: bash

   uv run ruff check --output-format concise lecture1/linters_demo.py

.. code-block:: text

   lecture1/linters_demo.py:1:1: I001 [*] Import block is un-sorted or un-formatted
   lecture1/linters_demo.py:1:8: F401 [*] `os` imported but unused
   lecture1/linters_demo.py:2:8: F401 [*] `sys` imported but unused
   lecture1/linters_demo.py:3:8: F401 [*] `math` imported but unused
   Found 4 errors.
   [*] 4 fixable with `--fix`.

Each line starts with where: the file, the line, the column. Then comes a
code, which is the name of a rule, and a sentence.

- ``I001``: the imports are not sorted. ``F401``: an import is never
  used.
- ``[*]`` marks a problem that ``ruff check --fix`` can fix safely.
- Ruff 0.17 turns on 407 rules by default
  (``ruff check --show-settings`` lists them). The comparison
  ``x == True`` (rule ``E712``) is not one of them, so it is not
  reported.

Turning On More Rules
^^^^^^^^^^^^^^^^^^^^^

``--extend-select`` adds rules to the default set. Here it adds ``E712``
(a comparison to ``True``) and ``PLR2004`` (a magic value in a comparison):

.. code-block:: bash

   uv run ruff check --output-format concise \
       --extend-select E712,PLR2004 lecture1/linters_demo.py

.. code-block:: text

   lecture1/linters_demo.py:1:1: I001 [*] Import block is un-sorted or un-formatted
   lecture1/linters_demo.py:1:8: F401 [*] `os` imported but unused
   lecture1/linters_demo.py:2:8: F401 [*] `sys` imported but unused
   lecture1/linters_demo.py:3:8: F401 [*] `math` imported but unused
   lecture1/linters_demo.py:13:4: E712 Avoid equality comparisons to `True`; use `x:` for truth checks
   Found 5 errors.
   [*] 4 fixable with `--fix` (1 unsafe fix available with `--fix --unsafe-fixes`).

``E712`` now reports ``x == True``. ``PLR2004`` still reports nothing: it
checks numbers in comparisons, and ``3.14159`` is in an assignment. To keep
extra rules for the whole project, list them under ``[tool.ruff.lint]`` in
``pyproject.toml``.

Ruff Formats the Code
^^^^^^^^^^^^^^^^^^^^^

``--diff`` shows what ``ruff format`` would change, without changing the
file:

.. code-block:: bash

   uv run ruff format --diff lecture1/linters_demo.py

.. code-block:: text

   --- lecture1/linters_demo.py
   +++ lecture1/linters_demo.py
   @@ -5,7 +5,7 @@

    def calculate_area(radius):
        pi = 3.14159  # Magic number
   -    area=pi*radius**2  # No spaces
   +    area = pi * radius**2  # No spaces
        return area



   1 file would be reformatted

A line starting with ``-`` is removed; a line starting with ``+``
replaces it. The formatter added spaces around ``=`` and ``*``. It left
``radius**2`` without spaces: Ruff writes a power of two simple operands
that way.

Ruff in VS Code
^^^^^^^^^^^^^^^

You will not type these commands often. With the Ruff extension installed,
put this in ``.vscode/settings.json``, and the editor runs Ruff each time
you save:

.. code-block:: json

   {
       "editor.formatOnSave": true,
       "editor.defaultFormatter": "charliermarsh.ruff",
       "editor.codeActionsOnSave": {
           "source.fixAll.ruff": "explicit",
           "source.organizeImports.ruff": "explicit"
       }
   }

- **Format on save**: formats the file each time you save it.
- **Fix all**: applies the fixes marked ``[*]``, such as removing an
  unused import.
- **Organize imports**: sorts the imports (rule ``I001``).


The Setup Check
---------------

``lecture1/verify_setup.py`` checks the five things you set up. Each check
prints one line that starts with ``[ OK ]`` or ``[FAIL]``:

1. Python is version 3.12, the version ROS 2 Jazzy uses.
2. Python runs inside a virtual environment.
3. The environment can see Ubuntu's packages (ROS 2 needs them from
   Lecture 9).
4. NumPy is installed and below version 2.
5. The ``ruff`` command is available.

Run it from the root of the course repository (Step 5 on the
:doc:`Python setup page </setup/python_setup>`). Run it again whenever
something stops working.

.. code-block:: bash

   uv run lecture1/verify_setup.py

A working setup prints:

.. code-block:: text

   [ OK ] Python 3.12 (need 3.12)
   [ OK ] virtual environment at .../enpm605-spring-2027-python/.venv
   [ OK ] system site packages visible
   [ OK ] NumPy 1.26.4 (need below 2)
   [ OK ] Ruff at .../enpm605-spring-2027-python/.venv/bin/ruff
   5 of 5 checks passed

If ``uv sync`` was run before ``uv venv``, the third check fails:

.. code-block:: text

   [ OK ] Python 3.12 (need 3.12)
   [ OK ] virtual environment at .../enpm605-spring-2027-python/.venv
   [FAIL] system site packages hidden: run 'uv venv --clear --python /usr/bin/python3 --system-site-packages', then 'uv sync'
   [ OK ] NumPy 1.26.4 (need below 2)
   [ OK ] Ruff at .../enpm605-spring-2027-python/.venv/bin/ruff
   4 of 5 checks passed

Paths are shortened to ``.../enpm605-spring-2027-python/.venv``; yours show
your full path. To fix it, run the two commands the ``[FAIL]`` line prints. The first one
has ``--clear`` because ``.venv`` already exists: it deletes and recreates
the folder.


Before Lecture 1
----------------

- Ubuntu 24.04 runs on your laptop, with Git and curl installed, and you
  know the ten shell commands.
- VS Code is installed, with the Python and Ruff extensions.
- ``uv --version`` prints ``uv 0.13.0``.
- You cloned the course repository and ran ``uv venv`` and then ``uv sync``
  (the :doc:`Git and GitHub refresher </preread/git-github>` covers cloning).
- VS Code uses the interpreter in ``.venv``, and ``code .`` opens the
  repository.
- ``uv run lecture1/verify_setup.py`` prints ``5 of 5 checks passed``. We
  run it together in Lecture 1.
