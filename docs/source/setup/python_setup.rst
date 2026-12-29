====================================================
Python Development Environment
====================================================

.. _setup-python:

You write and run course code in **VS Code**, in a Python virtual
environment that **uv** creates. Everything is installed natively on
Ubuntu 24.04. The :doc:`Python Tools </preread/python-tools>` pre-read
explains the tools and each step below. Read it before Lecture 1.

A **virtual environment** is a folder (``.venv``) with its own Python
packages, separate from Ubuntu's. **uv** is a Python package and project
manager that creates the virtual environment and installs the packages
the course lists in ``pyproject.toml``. The pre-read explains both, and
why Ubuntu needs them.

Required Software
-----------------

.. list-table::
   :header-rows: 1
   :widths: 30 70
   :class: compact-table

   * - Software
     - Install guide
   * - Visual Studio Code
     - `VS Code on Linux <https://code.visualstudio.com/docs/setup/linux>`_
   * - uv
     - `Installing uv <https://docs.astral.sh/uv/getting-started/installation/>`_

VS Code Extensions
------------------

- `Python <https://marketplace.visualstudio.com/items?itemName=ms-python.python>`_
  (Microsoft): Python language support.
- `Ruff <https://marketplace.visualstudio.com/items?itemName=charliermarsh.ruff>`_
  (Astral Software): linting and formatting in the editor.

Step 1: Install uv
------------------

Install the version the course uses, then open a new terminal and check it.
The command needs ``curl``, which you installed on the
:doc:`Ubuntu page </setup/ubuntu_setup>`:

.. code-block:: bash

   curl -LsSf https://astral.sh/uv/0.13.0/install.sh | sh
   uv --version

Expected output:

.. code-block:: text

   uv 0.13.0 (x86_64-unknown-linux-gnu)

Step 2: Create the Course Environment
-------------------------------------

Clone the `course repository
<https://github.com/rubixcubic/enpm605-spring-2027-python>`_ and go into
its root folder. The repository is public, so Git asks for no login:

.. code-block:: bash

   git clone https://github.com/rubixcubic/enpm605-spring-2027-python.git
   cd enpm605-spring-2027-python

Then, from that folder:

.. code-block:: bash

   uv venv --python /usr/bin/python3 --system-site-packages
   uv sync

- ``uv venv`` creates ``.venv`` with Ubuntu's Python 3.12.
- ``--system-site-packages`` lets ``.venv`` see Ubuntu's packages. ROS 2
  needs them from Lecture 9.
- ``uv sync`` installs the packages listed in ``pyproject.toml``.

.. warning::

   Run ``uv venv`` first. If you run ``uv sync`` first, uv creates a
   ``.venv`` that cannot see Ubuntu's packages. To fix it, delete
   ``.venv``, then run ``uv venv`` and ``uv sync`` in that order.

Step 3: Keep NumPy Below Version 2
----------------------------------

ROS 2 Jazzy's packages are built on Ubuntu 24.04 against NumPy 1.26.4.
``pyproject.toml`` pins ``numpy<2``. See the warning on the
:ref:`ROS 2 setup page <setup-ros>` for what happens with NumPy 2.

Step 4: Find and Remove Packages That Hide Ubuntu's
---------------------------------------------------

``pip install --user`` puts packages in
``~/.local/lib/python3.12/site-packages``. ``.venv`` sees that folder
too, and a package there hides Ubuntu's copy of the same package. Check
which copy of OpenCV Python loads, and list what pip installed there:

.. code-block:: bash

   uv run python -c "import cv2; print(cv2.__file__)"
   python3 -m pip list --user

If ``cv2`` loads from ``~/.local``, remove it by the name ``pip list``
prints (``opencv-python``, not ``cv2``):

.. code-block:: bash

   python3 -m pip uninstall --break-system-packages opencv-python

If the first command prints ``No module named 'cv2'``, skip this step:
Ubuntu's OpenCV arrives with ROS 2 in Lecture 9. If the second command
prints ``No module named pip``, your laptop has no pip (a new Ubuntu
24.04 has none), so pip installed nothing: skip this step too. The
pre-read shows the output of each command.

Step 5: Verify the Setup
------------------------

.. code-block:: bash

   uv run lecture1/verify_setup.py

A working setup prints five ``[ OK ]`` lines and ``5 of 5 checks
passed``. The pre-read shows the
full output, and a failing one.

.. _setup-numpy-ros:

NumPy and Matplotlib next to ROS 2
----------------------------------

Lecture 6 uses NumPy and Matplotlib. This section shows where both come
from in the course environment, why NumPy stays below version 2, and
which copy Python takes when a package is installed more than once. The
programs are in ``lecture6/`` of the course repository. The folders in
the outputs are those of the instructor's PC.

.. The listings below carry the markers of Lecture 6's listing tool. Check them with
   slide_deck/latex/lectures/lecture6/code/sync_listings.py --check docs/source/setup/python_setup.rst

uv Adds Matplotlib to the Course Project
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The course repository lists Matplotlib as a dependency. It was added
with one command, from the root of the repository:

.. code-block:: bash

   uv add matplotlib

.. output: uv_add.txt all

.. code-block:: text

   Resolved 18 packages in 5ms
   Installed 9 packages in 15ms
    + contourpy==1.3.3
    + cycler==0.12.1
    + fonttools==4.66.1
    + kiwisolver==1.5.1
    + matplotlib==3.11.2
    + pillow==12.3.0
    + pyparsing==3.3.3
    + python-dateutil==2.9.0.post0
    + six==1.17.0

``pyproject.toml`` after it:

.. code-block:: toml

   [project]
   name = "enpm605-spring-2027"
   version = "0.1.0"
   requires-python = "==3.12.*"
   dependencies = [
       "matplotlib>=3.11.2",
       "numpy<2",
   ]

- uv's guide (`Managing dependencies
  <https://docs.astral.sh/uv/concepts/projects/dependencies/>`_): "An
  entry will be added in the ``project.dependencies`` field", with a
  lower bound, here ``>=3.11.2``, for the newest version that fits.
- ``uv.lock`` records the exact version of each package, and ``.venv``
  gets them: Matplotlib 3.11.2 and 8 packages it needs, directly or
  through another package.
- After you pull the course repository, ``uv sync`` installs what
  ``uv.lock`` lists.

.. warning::

   ``numpy<2`` stays. ROS 2 Jazzy is built against Ubuntu's NumPy
   1.26.4 (:ref:`ROS 2 setup <setup-ros>`), and NumPy's page for
   package authors (`For downstream package authors
   <https://numpy.org/doc/stable/dev/depending_on_numpy.html>`_) says:
   "When you build wheels for your package using a NumPy 1.xx version at
   build time, those will not work with NumPy 2.0".

Both Packages Come from the Course Environment
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code: lecture6/where_from.py all

.. code-block:: python
   :caption: lecture6/where_from.py

   """Print the version of NumPy and Matplotlib, and the folder of each."""

   from pathlib import Path

   import matplotlib
   import numpy

   for module in (numpy, matplotlib):
       folder = str(Path(module.__file__).parent)
       folder = folder.replace(str(Path.cwd()), ".")  # Shorter paths
       folder = folder.replace(str(Path.home()), "~")
       print(module.__name__, module.__version__, folder)

.. code-block:: bash

   uv run lecture6/where_from.py

.. output: where_from.txt all

.. code-block:: text

   numpy 1.26.4 ./.venv/lib/python3.12/site-packages/numpy
   matplotlib 3.11.2 ./.venv/lib/python3.12/site-packages/matplotlib

- ``__file__`` is the file a module was loaded from. Both come from
  ``.venv``, installed by uv.
- NumPy 1.26.4 is the version Jazzy was built against, so ROS 2's
  packages work with it when they run in ``.venv`` (Lecture 9).

Python Takes a Package from the First Folder That Has It
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code: lecture6/package_folders.py all

.. code-block:: python
   :caption: lecture6/package_folders.py

   """Print the folders Python searches for installed packages, in order."""

   import sys
   from pathlib import Path

   for folder in sys.path:
       if folder.endswith("packages"):
           folder = folder.replace(str(Path.cwd()), ".")  # Shorter paths
           print(folder.replace(str(Path.home()), "~"))

.. output: package_folders.txt all

.. code-block:: text

   ./.venv/lib/python3.12/site-packages
   ~/.local/lib/python3.12/site-packages
   /usr/local/lib/python3.12/dist-packages
   /usr/lib/python3/dist-packages
   /usr/lib/python3.12/dist-packages

- ``sys.path`` (Lecture 2) in ``.venv``: its own folder first, then
  ``~/.local`` (where ``pip install --user`` puts packages, Step 4
  above), then Ubuntu's folders.
- The instructor's PC also has two other copies of Matplotlib:

.. output: other_matplotlib.txt all

.. code-block:: text

   ~/.local: 3.10.7
   apt: 3.6.3-1ubuntu5

- Python takes Matplotlib 3.11.2 from ``.venv``, the first folder that
  has it.
- A package that ``.venv`` does not have, such as Ubuntu's OpenCV
  (Step 4 above), still comes from a
  later folder, so a copy in ``~/.local`` can still hide Ubuntu's.

A Leftover from apt: Matplotlib's 3D Tools
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. code: lecture6/mpl_toolkits_check.py all

.. code-block:: python
   :caption: lecture6/mpl_toolkits_check.py

   """Print the folder Python loads mpl_toolkits from (Matplotlib's add-ons)."""

   from pathlib import Path

   import matplotlib.pyplot  # noqa: F401
   import mpl_toolkits

   for folder in mpl_toolkits.__path__:
       folder = folder.replace(str(Path.cwd()), ".")  # Shorter paths
       print(folder.replace(str(Path.home()), "~"))

On the instructor's PC:

.. output: mpl_toolkits_check.txt all short

.. code-block:: text

   .../site-packages/matplotlib/projections/__init__.py:63: UserWarning: Unable to import Axes3D. This may be due to multiple versions of Matplotlib being installed (e.g. as a system package and as a pip package). As a result, the 3D projection is not available.
     warnings.warn("Unable to import Axes3D. This may be due to multiple versions of "
   /usr/lib/python3/dist-packages/mpl_toolkits

.. output: mpl_toolkits_owner.txt all

.. code-block:: text
   :caption: dpkg -S /usr/lib/python3/dist-packages/mpl_toolkits/__init__.py

   python3-matplotlib: /usr/lib/python3/dist-packages/mpl_toolkits/__init__.py

- Importing ``matplotlib.pyplot`` prints a ``UserWarning``: "Unable to
  import Axes3D". 3D plots are then unavailable. 2D plots, all this
  course uses, work.
- ``mpl_toolkits`` is a folder of Matplotlib's add-ons, 3D plots
  among them. apt's ``python3-matplotlib`` 3.6.3 has
  ``mpl_toolkits/__init__.py``; the copy that comes with Matplotlib
  3.11.2 has none.
- `PEP 420 <https://peps.python.org/pep-0420/>`_: "If
  ``<directory>/foo/__init__.py`` is found, a regular package is
  imported and returned". A folder without ``__init__.py`` is only
  recorded while the search goes on, so apt's copy, in a later folder,
  wins.
- In a ``.venv`` made without ``--system-site-packages``, with the same
  NumPy and Matplotlib, Python loads the 3.11.2 copy and prints no
  warning:

.. output: mpl_toolkits_nosys.txt all

.. code-block:: text

   <scratch>/.venv/lib/python3.12/site-packages/mpl_toolkits

- Why apt's copy is there: ``ros-jazzy-desktop`` needs it, through
  ``rqt_plot`` (the matching line of ``apt-cache depends`` for each of
  three packages):

.. output: apt_chain.txt all

.. code-block:: text

   $ apt-cache depends ros-jazzy-desktop | grep rqt-common-plugins
     Depends: ros-jazzy-rqt-common-plugins
   $ apt-cache depends ros-jazzy-rqt-common-plugins | grep rqt-plot
     Depends: ros-jazzy-rqt-plot
   $ apt-cache depends ros-jazzy-rqt-plot | grep python3-matplotlib
     Depends: python3-matplotlib

Do not remove ``python3-matplotlib``: ROS 2's tools need it, and the
course environment needs ``--system-site-packages`` for ROS 2 from
Lecture 9.
