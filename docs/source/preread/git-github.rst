====================================================
Git and GitHub Refresher
====================================================

.. admonition:: Read this before Lecture 1
   :class: important

   This page is **pre-read material**, not lecture content. The course
   does not teach Git and GitHub: the :doc:`home page </index>` says you
   must already use them well (clone, branch, commit, push and pull,
   resolve a merge conflict, and open and review a pull request). This page
   is a refresher, not a tutorial. A student who knows Git can skim it.

   You need Git for Lecture 1: you clone the course repository in the
   :doc:`Python setup </setup/python_setup>`, and you use Git for the work
   that follows.

.. contents:: On this page
   :local:
   :depth: 1


What the Course Assumes
-----------------------

You can do each of these without looking it up:

- **Clone** a repository, and read the output of ``git status``.
- **Commit** your work: change files, stage them, commit them.
- Work on a **branch**, and **merge** it, including a merge **conflict**.
- **Push** your commits to GitHub and **pull** other people's commits.
- Open a **pull request** on GitHub, and review one.

The course repository is on GitHub. The setup pages ask you to clone it
and nothing more. You install Git on the
:doc:`Ubuntu page </setup/ubuntu_setup>` (``sudo apt install git``): on
Ubuntu 24.04 that is git version 2.43.0, the version of the outputs below.


A Worked Session
----------------

Every output below was recorded by a script in a scratch repository, with
git version 2.43.0. The script only shortens the folder of the remote
(``/tmp/enpm605_git/github.git`` becomes ``github.git``). Commit hashes (such as ``cd52b66``) change on every run, so yours
differ. A local folder, ``github.git``, plays the part of GitHub. On GitHub
the address is an SSH address, such as ``git@github.com:owner/repository.git`` (see
`Authentication`_ below). The names and e-mail addresses are made up.

Step 1: Clone
^^^^^^^^^^^^^

``git clone`` copies a repository, with its whole history, to your laptop,
and remembers where it came from under the name ``origin``.

.. code-block:: bash

   git clone github.git robot-notes
   cd robot-notes

.. code-block:: text

   Cloning into 'robot-notes'...
   done.

Git writes the name and e-mail address you set into every commit. Set them
in this repository only (the recorded run does it this way, to leave the
settings of the PC alone):

.. code-block:: bash

   git config user.name "Sam Student"
   git config user.email "sam.student@example.com"
   git config --local --list

.. code-block:: text

   core.repositoryformatversion=0
   core.filemode=true
   core.bare=false
   core.logallrefupdates=true
   remote.origin.url=github.git
   remote.origin.fetch=+refs/heads/*:refs/remotes/origin/*
   branch.main.remote=origin
   branch.main.merge=refs/heads/main
   user.name=Sam Student
   user.email=sam.student@example.com

The ``remote.origin.url`` line is the address the clone came from:

.. code-block:: bash

   git remote -v

.. code-block:: text

   origin	github.git (fetch)
   origin	github.git (push)

Step 2: Status, Add, Commit
^^^^^^^^^^^^^^^^^^^^^^^^^^^

``git status`` is the command you run most. Right after a clone:

.. code-block:: bash

   git status

.. code-block:: text

   On branch main
   Your branch is up to date with 'origin/main'.

   nothing to commit, working tree clean

Add a function to ``robot.py``. ``git status`` now lists it as modified,
and ``git diff`` shows the change line by line (``+`` marks an added
line):

.. code-block:: bash

   git status

.. code-block:: text

   On branch main
   Your branch is up to date with 'origin/main'.

   Changes not staged for commit:
     (use "git add <file>..." to update what will be committed)
     (use "git restore <file>..." to discard changes in working directory)
   	modified:   robot.py

   no changes added to commit (use "git add" and/or "git commit -a")

.. code-block:: bash

   git diff

.. code-block:: text

   diff --git a/robot.py b/robot.py
   index 12bc1b4..001fe45 100644
   --- a/robot.py
   +++ b/robot.py
   @@ -1,2 +1,6 @@
    def speed_limit():
        return 1.0
   +
   +
   +def stop_distance(speed):
   +    return speed * 0.5

A commit holds only what you **stage** first. ``git add`` stages a file:

.. code-block:: bash

   git add robot.py
   git status

.. code-block:: text

   On branch main
   Your branch is up to date with 'origin/main'.

   Changes to be committed:
     (use "git restore --staged <file>..." to unstage)
   	modified:   robot.py

``git add`` itself prints nothing. Now commit, and read the history:

.. code-block:: bash

   git commit -m "Add stop_distance"

.. code-block:: text

   [main cd52b66] Add stop_distance
    1 file changed, 4 insertions(+)

.. code-block:: bash

   git log --oneline

.. code-block:: text

   cd52b66 Add stop_distance
   21e3b0f Start the project

Step 3: Branch and Switch
^^^^^^^^^^^^^^^^^^^^^^^^^

A **branch** is a line of commits you can work on without touching ``main``.
``git switch -c`` creates a branch and moves to it. Here the branch changes
the speed limit in ``robot.py`` from 1.0 to 2.0:

.. code-block:: bash

   git switch -c faster-robot

.. code-block:: text

   Switched to a new branch 'faster-robot'

After editing the file, stage it and commit:

.. code-block:: bash

   git add robot.py
   git commit -m "Raise the speed limit to 2.0"

.. code-block:: text

   [faster-robot b069999] Raise the speed limit to 2.0
    1 file changed, 1 insertion(+), 1 deletion(-)

.. code-block:: bash

   git branch

.. code-block:: text

   * faster-robot
     main

The ``*`` marks the branch you are on. Go back to ``main``:

.. code-block:: bash

   git switch main

.. code-block:: text

   Switched to branch 'main'
   Your branch is ahead of 'origin/main' by 1 commit.
     (use "git push" to publish your local commits)

Step 4: Merge, With One Conflict
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

While the branch exists, ``main`` moves too. Here you edit the same
line of ``robot.py`` on ``main``, from 1.0 to 1.5, then stage and commit it:

.. code-block:: bash

   git add robot.py
   git commit -m "Raise the speed limit to 1.5"

.. code-block:: text

   [main 9616b64] Raise the speed limit to 1.5
    1 file changed, 1 insertion(+), 1 deletion(-)

Both branches changed the same line, so Git cannot choose. ``git merge``
brings the branch into the one you are on, and stops:

.. code-block:: bash

   git merge faster-robot

.. code-block:: text

   Auto-merging robot.py
   CONFLICT (content): Merge conflict in robot.py
   Automatic merge failed; fix conflicts and then commit the result.

.. code-block:: bash

   git status

.. code-block:: text

   On branch main
   Your branch is ahead of 'origin/main' by 2 commits.
     (use "git push" to publish your local commits)

   You have unmerged paths.
     (fix conflicts and run "git commit")
     (use "git merge --abort" to abort the merge)

   Unmerged paths:
     (use "git add <file>..." to mark resolution)
   	both modified:   robot.py

   no changes added to commit (use "git add" and/or "git commit -a")

``git status`` lists the options: fix the file and commit, or
``git merge --abort`` to go back to before the merge. Git wrote both
versions into ``robot.py``:

.. code-block:: bash

   cat robot.py

.. code-block:: text

   def speed_limit():
   <<<<<<< HEAD
       return 1.5
   =======
       return 2.0
   >>>>>>> faster-robot


   def stop_distance(speed):
       return speed * 0.5

The lines between ``<<<<<<< HEAD`` and ``=======`` are the version on the
branch you are on (``main``, 1.5). The lines between ``=======`` and
``>>>>>>> faster-robot`` come from the branch you merge (2.0). To resolve
the conflict, edit the file to the text you want and delete the three
marker lines. Here the result keeps 1.5:

.. code-block:: python

   def speed_limit():
       return 1.5


   def stop_distance(speed):
       return speed * 0.5

Stage the file to say it is resolved, then commit. The commit makes the
merge:

.. code-block:: bash

   git add robot.py
   git commit -m "Merge faster-robot, keep the 1.5 limit"

.. code-block:: text

   [main d749ea6] Merge faster-robot, keep the 1.5 limit

.. code-block:: bash

   git log --oneline --graph

.. code-block:: text

   *   d749ea6 Merge faster-robot, keep the 1.5 limit
   |\
   | * b069999 Raise the speed limit to 2.0
   * | 9616b64 Raise the speed limit to 1.5
   |/
   * cd52b66 Add stop_distance
   * 21e3b0f Start the project

The graph shows the two lines of work, and the merge commit that joins them.

Step 5: Push
^^^^^^^^^^^^

``git push`` sends your commits to ``origin``. The line ``21e3b0f..d749ea6``
means: the remote ``main`` moves from the first commit to the second.

.. code-block:: bash

   git push origin main

.. code-block:: text

   To github.git
      21e3b0f..d749ea6  main -> main

Step 6: Pull
^^^^^^^^^^^^

A classmate pushed a commit to ``main``. ``git fetch`` downloads what is new
and changes none of your files:

.. code-block:: bash

   git fetch

.. code-block:: text

   From github
      d749ea6..3aa0dd7  main       -> origin/main

.. code-block:: bash

   git status

.. code-block:: text

   On branch main
   Your branch is behind 'origin/main' by 1 commit, and can be fast-forwarded.
     (use "git pull" to update your local branch)

   nothing to commit, working tree clean

``git pull`` fetches and then merges. Your branch has no commit the remote
lacks, so Git moves it forward without a merge commit (a **fast-forward**):

.. code-block:: bash

   git pull

.. code-block:: text

   Updating d749ea6..3aa0dd7
   Fast-forward
    README.md | 2 ++
    1 file changed, 2 insertions(+)

.. code-block:: bash

   git log --oneline

.. code-block:: text

   3aa0dd7 Point the README to robot.py
   d749ea6 Merge faster-robot, keep the 1.5 limit
   9616b64 Raise the speed limit to 1.5
   b069999 Raise the speed limit to 2.0
   cd52b66 Add stop_distance
   21e3b0f Start the project

If you had made a commit of your own, and the classmate's commit touched the
same lines, ``git pull`` would stop with a conflict. You resolve it as in
Step 4.


Authentication
--------------

GitHub needs to know who you are when you push, and when you clone a private
repository. GitHub Docs describe two ways. The quotes below come from those
pages, which you should read for the steps.

- **SSH.** "When you connect via SSH, you authenticate using a private key
  file on your local machine". You "must also add the public SSH key to your
  account on GitHub before you use the key to authenticate or sign
  commits". With SSH keys, "you can connect to GitHub without supplying your
  username and personal access token at each visit"
  (`About SSH <https://docs.github.com/en/authentication/connecting-to-github-with-ssh/about-ssh>`_).
  The steps are in
  `Generating a new SSH key and adding it to the ssh-agent <https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent>`_
  and
  `Adding a new SSH key to your GitHub account <https://docs.github.com/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account>`_.
- **HTTPS.** "If you're cloning GitHub repositories using HTTPS, we
  recommend you use GitHub CLI or Git Credential Manager (GCM) to remember
  your credentials"
  (`Caching your GitHub credentials in Git <https://docs.github.com/en/get-started/git-basics/caching-your-github-credentials-in-git>`_).
  A personal access token is the other credential GitHub names; see
  `Managing your personal access tokens <https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens>`_.


A Pull Request on GitHub
------------------------

A **pull request** proposes that the commits of your branch are merged into
another branch (the base branch), and other people review them first. You
push the branch first (Step 5, with the branch name in place of ``main``).
Then, on GitHub.com, as
`Creating a pull request <https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/creating-a-pull-request>`_
describes:

1. "On GitHub, navigate to the main page of the repository".
2. "In the "Branch" menu, choose the branch that contains your commits".
3. Above the list of files, in the yellow banner, click **Compare & pull
   request**.
4. "Use the base branch dropdown menu to select the branch where you want to
   merge your changes".
5. "Type a title and description for your pull request".
6. "To create a pull request that is ready for review, click **Create Pull
   Request**".

The page also says that, in a public repository, "you must have write access
to the head or the source branch" to open a pull request.

To review a pull request, you open its **Files changed** tab, hover over a
line, click the comment icon, and write the comment. Then, "above the
changed code, click **Review changes**", write a summary, choose a review
type, and click **Submit review**
(`Reviewing proposed changes in a pull request <https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/reviewing-proposed-changes-in-a-pull-request>`_).
The types are:

- **Comment**: general feedback, without approving the changes.
- **Approve**: feedback, and approval to merge the changes.
- **Request changes**: feedback that must be addressed before the pull
  request can be merged.

To make a new repository on GitHub, you select the plus icon in the
upper-right corner of any page, click **New repository**, choose the owner,
a name and a visibility, and click **Create repository**
(`Creating a new repository <https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository>`_).
