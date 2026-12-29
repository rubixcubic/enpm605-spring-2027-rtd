====================================================
Ubuntu
====================================================

.. _setup-ubuntu:

The course uses **Ubuntu Desktop 24.04 LTS (Noble Numbat)**. ROS 2
Jazzy, the ROS version this course uses, is built for this release.

- Download: `Ubuntu Desktop <https://ubuntu.com/download/desktop>`_
- Installation guide:
  `Install Ubuntu Desktop <https://ubuntu.com/tutorials/install-ubuntu-desktop>`_

The syllabus asks for Ubuntu **installed natively**: Ubuntu runs on the
laptop itself. It can be the only operating system, or it can sit next to
Windows, and you pick one of the two each time the laptop starts. The
installation guide covers both cases:

- "If your device currently has another operating system installed, you
  will receive additional options to install Ubuntu alongside that OS
  rather than replacing it".
- Its last part is for a laptop where Windows BitLocker is on:
  "Installing Ubuntu alongside Windows with BitLocker".
- Before you start: "it is always recommended to back up your data prior
  to installation".

A virtual machine and WSL (Windows Subsystem for Linux) are not supported
in this course. If you cannot install Ubuntu on your laptop, email the
instructor before the first class.

Use this course to learn Linux. You should know at least these shell
commands: ``ls``, ``pwd``, ``cd``, ``mv``, ``mkdir``, ``rm``,
``source``, ``touch``, ``man``, and ``grep``.

After You Install Ubuntu
------------------------

Open a terminal (``Ctrl+Alt+T``) and check the release:

.. code-block:: bash

   lsb_release -a

.. code-block:: text

   Distributor ID: Ubuntu
   Description:    Ubuntu 24.04.5 LTS
   Release:        24.04
   Codename:       noble

The last number of the description (``.5`` here) may differ on your
laptop. ``Release`` must say ``24.04``.

Then update the system, and install Git and curl (a tool that downloads
files from the command line):

.. code-block:: bash

   sudo apt update
   sudo apt upgrade
   sudo apt install git curl
   git --version

.. code-block:: text

   git version 2.43.0

A new Ubuntu Desktop 24.04 has neither Git nor curl: neither is in the
`list of packages of the Ubuntu 24.04 installation image <https://releases.ubuntu.com/24.04/ubuntu-24.04.5.1-desktop-amd64.manifest>`_. The :doc:`Python setup </setup/python_setup>` uses both:
curl to install uv, and Git to clone the course repository.
