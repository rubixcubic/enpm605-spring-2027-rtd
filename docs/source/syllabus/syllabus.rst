Syllabus
========

.. role:: quiz
.. role:: assignment
.. role:: no-class

.. warning::

   This syllabus is **tentative**. Topics, dates, and weights may change
   before the semester starts and while it runs. **ELMS-Canvas** has the
   authoritative version.

Grade Breakdown
---------------

.. list-table::
   :header-rows: 1
   :widths: 60 20
   :class: compact-table

   * - Component
     - Weight
   * - Individual Assignments (2)
     - 30%
   * - Quizzes (5)
     - 15%
   * - Participation/Engagement
     - 5%
   * - Team Projects (2)
     - 30%
   * - Final Project
     - 20%
   * - **Total**
     - **100%**

There is no final exam.

You earn the Participation/Engagement grade through the off-class
exercises: the exercises posted with each lecture, which you complete
outside class. How you submit them and how they are counted: [TBD].

Each of the three project grades (Team Project 1, Team Project 2 and the
Final Project) is 60% team project grade and 40% peer review score. See
:ref:`Peer Review <peer-review>`.


Course Policies
---------------

.. grid:: 1 1 2 2
    :gutter: 3

    .. grid-item-card:: Late Work
        :class-card: sd-border-info

        - 10% deduction per calendar day late.
        - The deduction stops at 30% (3 days).
        - Work submitted more than 3 days late earns zero.

    .. grid-item-card:: AI Tools
        :class-card: sd-border-info

        - AI tools are **not** permitted for the individual assignments.
        - On the team projects and the final project, an AI tool may
          explain a concept, an error message or a piece of syntax. It
          may **not** write code that you submit.
        - Any team member may be asked to explain any part of the
          submission.

    .. grid-item-card:: Code Style
        :class-card: sd-border-info

        - The code you submit for an assignment is checked against
          `PEP 8 <https://peps.python.org/pep-0008/>`__, Python's
          official style guide.

    .. grid-item-card:: Quizzes
        :class-card: sd-border-info

        - Quizzes take the first 20 minutes of class. They are
          closed-notes: no slides, and no software to test code.
        - If you are not a remote/online student and miss class, take
          the quiz another day with a 10% penalty, or with no penalty if
          you are excused (doctor's note, supervisor's note, and so on).
        - Online/remote students: email me the day and time you plan to
          take each quiz.
        - Each quiz opens with an honor pledge: "I pledge on my honor
          that I have not given or received any unauthorized assistance
          on this examination". For a quiz, unauthorized means notes,
          slides, books or websites; an AI tool; help from another
          person. You also pledge not to share or discuss the questions
          or the answers with any other student.
        - You answer True to accept the pledge. Answering False, or
          breaking the pledge, gives a grade of zero on that quiz.

    .. grid-item-card:: Peer Review
        :class-card: sd-border-info

        - Each team project grade and the final project grade is 60% team
          project grade and 40% peer review score.
        - You fill in the peer review form within 48 hours of every
          project deadline. It is not optional.
        - :ref:`Peer Review <peer-review>` has the form, the formula and
          the rules.


.. _peer-review:

Peer Review
-----------

Your project grade is not purely a team grade. Each of the three project grades
(Team Project 1, Team Project 2 and the Final Project) has two parts:

.. list-table::
   :header-rows: 1
   :widths: 70 30
   :class: compact-table

   * - Component
     - Share
   * - Team project grade
     - 60%
   * - Peer review score
     - 40%

- Each student fills in the peer review form on the course site within
  **48 hours** of every project deadline. The form sends the answers to the
  instructor. [TBD: link to the peer review form]
- The form is **not optional**. Not submitting yours forfeits your own peer
  review score for that project. Your teammates' scores are unaffected.
- Each member is responsible for understanding the **whole** submission, not
  only the part they wrote. You may be asked to walk through any part of it.
- Ratings are confidential. Teammates see only their final peer score, never
  who rated them what, and never the comments.

.. important::

   Forty percent is a lot, and that is deliberate. On a team project, the
   person who knows who did the work is not the instructor. The form rates
   **contribution**, not whether people liked each other.


The form
^^^^^^^^

Rate each teammate, **and yourself**, on five criteria.

Scale: **1** = well below what the team needed, **3** = a fair share,
**5** = carried more than their share, and did it well.

.. list-table::
   :header-rows: 1
   :widths: 5 25 70
   :class: compact-table

   * - #
     - Criterion
     - What it means
   * - 1
     - Technical contribution
     - Wrote, debugged, or tested a meaningful part of the submission.
   * - 2
     - Reliability
     - Did what they said, when they said. Told the team early when they
       could not.
   * - 3
     - Communication
     - Kept the team informed, asked when stuck, answered when asked.
   * - 4
     - Understanding
     - Can explain any part of the submission, including parts they did
       not write.
   * - 5
     - Collaboration
     - Reviewed others' work, helped unblock teammates, handled
       disagreement well.

**One required sentence per teammate** that describes the specific thing they
contributed. "Worked hard" and "did their part" do not count. "Wrote the
obstacle-detection subscriber and found the timer bug in the search
node" does.

**Your self-rating** is not used in your score. It is compared with what your
teammates said, and a large gap is one of the things that triggers a
conversation.

**One optional question:** is there anything the instructor should know
about how this team worked?


How to submit
^^^^^^^^^^^^^

Fill in the peer review form on the course site. The form builds one
message and sends it to the instructor. It has one block per teammate with
the five ratings and the sentence, then your own block, then the optional
question. You do not write an email by hand.


How the score is computed
^^^^^^^^^^^^^^^^^^^^^^^^^

For each student, take the mean of the ratings **received** from teammates
across all five criteria. Call it :math:`R`. Take the team's mean of all
:math:`R` values. Call it :math:`T`. The student's peer factor is

.. math::

   F = \frac{R}{T}, \quad \text{clamped to } [0.6,\ 1.1]

Peer score for the project :math:`= 40 \times F`, capped at 40. The team
project grade supplies the other 60.

What this does in practice:

- A team where everyone rates everyone 5 gets :math:`F = 1.0` for everyone.
  So does a team where everyone rates everyone 3. Generous ratings do not
  inflate anyone. Only **relative differences** move the score.
- One point below your teammates costs about 7 points. On a three-person team
  where two members are rated 4 and the third is rated 3,
  :math:`T = (4 + 4 + 3) / 3 = 3.67`. The third member gets
  :math:`F = 3 / 3.67 = 0.82` and a peer score of 40 × 0.82 = 32.8, a 7.2-point
  loss on a 100-point project.
- The clamp keeps a single project from being decided entirely by peer
  ratings. The floor is 0.6, so the worst case for a member who did
  contribute something is a 16-point loss. Genuine non-contribution is
  handled by the instructor, not by the formula.

**Worked example: Team X on Team Project 1**

Team X's project scored 82 out of 100. Three members: Alice, Bob and Carol.
Each rated the other two on the five criteria. Received ratings, averaged
over the five criteria:

.. list-table::
   :header-rows: 1
   :widths: 16 21 21 21 21
   :class: compact-table

   * - Rated
     - From Alice
     - From Bob
     - From Carol
     - Received mean :math:`R`
   * - Alice
     - (self)
     - 4.6
     - 4.4
     - 4.5
   * - Bob
     - 3.0
     - (self)
     - 3.2
     - 3.1
   * - Carol
     - 4.8
     - 4.6
     - (self)
     - 4.7

Team mean :math:`T = (4.5 + 3.1 + 4.7) / 3 = 4.1`. The table rounds
:math:`F` to two decimals before it multiplies.

.. list-table::
   :header-rows: 1
   :widths: 12 18 14 22 16 18
   :class: compact-table

   * - Student
     - :math:`R / T`
     - :math:`F` after clamp
     - Peer score (40 × :math:`F`, cap 40)
     - Team part (60% of 82)
     - Individual grade
   * - Alice
     - 4.5 / 4.1 = 1.10
     - 1.10
     - 40.0 (capped from 44)
     - 49.2
     - **89.2**
   * - Bob
     - 3.1 / 4.1 = 0.76
     - 0.76
     - 30.4
     - 49.2
     - **79.6**
   * - Carol
     - 4.7 / 4.1 = 1.15
     - 1.10
     - 40.0 (capped from 44)
     - 49.2
     - **89.2**

Read across a row. The team part is the same 49.2 for everyone, since it is
60% of the shared project grade. The peer part is where the rows differ.
Bob's teammates rated him about a point and a half below the others, and
that costs him roughly 10 points against them on a 100-point project. Alice
and Carol both hit the cap, so the small difference between them disappears.
The peer score rewards pulling your weight, not out-rating a teammate who
also pulled theirs.

**The same team, rating everyone 5.** Every :math:`R` would be 5.0,
:math:`T` would be 5.0, every :math:`F` would be 1.0, and every member would
receive 40 + 49.2 = 89.2. Generosity changes nothing.

**Then scaled.** Team Project 2 and the Final Project are computed the same
way. The Final Project is 20% of the course grade, so an individual grade of
79.6 on it gives 79.6 × 0.20 = 15.92 points of the course grade, and an
individual grade of 89.2 gives 89.2 × 0.20 = 17.84.

**With three members, one opinion carries a lot.** Each :math:`R` is the
mean of only two ratings. Bob's 3.1 came from a 3.0 and a 3.2, which agree,
so the score stands. If it had come from a 2.0 and a 4.2, the mean would be
the same 3.1 but the divergence rule below fires and the instructor reads
the comments before applying it.


Rules
^^^^^

- **Not submitting the evaluation forfeits your own peer score** for that
  project. Late evaluations are not accepted outside the documented-absence
  process.
- **No AI. Use your own sentences.**
- **Ratings that diverge sharply are read, not just averaged.** If one
  member rates a teammate two or more points below the others, or a
  self-rating differs from the received ratings by two or more points, the
  instructor reads the comments and may talk to the team before applying
  the score.
- **Reported non-contribution is a separate process.** If a teammate did
  not contribute to a project, say so in the optional question. The
  instructor follows up with the whole team, and the outcome may be a zero
  on the project for that member rather than a clamped factor.
- **Retaliation** for an honest evaluation is an academic integrity matter.


Where the formula comes from
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Dividing a student's mean received rating by the team mean is the standard
way of turning peer ratings into an individual weighting, in use since the
early 1990s. Goldfinch and Raeside [1]_ introduced it, and Conway, Kember,
Sivan and Wu [2]_ reduced it to the single multiplicative factor used here.
Kaufman, Felder and Fuller [3]_ applied it in engineering courses with
self-ratings excluded and a maximum factor of 1.10, which is the ceiling
used here. It is also the "adjustment factor" computed by CATME [4]_, the
most widely used peer evaluation instrument in engineering education,
whose five rating dimensions the criteria above condense, and the factor
computed by SPARK [5]_. The five sources apply the factor to the whole
team grade; this course applies it to the 40% peer share only, and adds a
floor of 0.6, so that a single project cannot be decided entirely by peer
ratings.

.. [1] Goldfinch, J. and Raeside, R. (1990). Development of a peer
   assessment technique for obtaining individual marks on a group project.
   *Assessment & Evaluation in Higher Education*, 15(3), 210 to 231.
.. [2] Conway, R., Kember, D., Sivan, A. and Wu, M. (1993). Peer assessment
   of an individual's contribution to a group project. *Assessment &
   Evaluation in Higher Education*, 18(1), 45 to 56.
   https://doi.org/10.1080/0260293930180104
.. [3] Kaufman, D. B., Felder, R. M. and Fuller, H. (2000). Accounting for
   individual effort in cooperative learning teams. *Journal of Engineering
   Education*, 89(2), 133 to 140.
   https://doi.org/10.1002/j.2168-9830.2000.tb00507.x
.. [4] Ohland, M. W., Loughry, M. L., Woehr, D. J., Bullard, L. G., Felder,
   R. M., Finelli, C. J., Layton, R. A., Pomeranz, H. R. and Schmucker,
   D. G. (2012). The Comprehensive Assessment of Team Member Effectiveness:
   development of a behaviorally anchored rating scale for self and peer
   evaluation. *Academy of Management Learning & Education*, 11(4),
   609 to 630. See also https://info.catme.org/instructor-faq/what-is-the-adjustment-factor/
.. [5] Freeman, M. and McKenzie, J. (2002). SPARK, a confidential web-based
   template for self and peer assessment of student teamwork: benefits of
   evaluating across different subjects. *British Journal of Educational
   Technology*, 33(5), 551 to 569. https://doi.org/10.1111/1467-8535.00291


.. _course-schedule:

Course Schedule
---------------

Lectures meet on **Tuesdays, 7:00 to 9:40 pm**. Section 0101 meets in
JMP 2121, and section RO01 is online through ELMS-Canvas. The first
lecture is **February 2, 2027**
and the last is **May 11, 2027**, the last day of classes. There is
**no class on Tuesday, March 16** (Spring Break, March 14 to 21), so the
course has 14 lectures over 15 weeks.

**Color key:** :quiz:`quizzes`;
:assignment:`assignments and projects posted/due`;
:no-class:`no class`.

.. list-table::
   :header-rows: 1
   :widths: 8 9 53 30
   :class: compact-table schedule-table

   * - Week
     - Date
     - Lecture
     - Deliverables
   * - Week 1
     - Feb 2
     - L1: Course Introduction and How Python Works
     -
   * - Week 2
     - Feb 9
     - L2: Python Fundamentals, Part I
     -
   * - Week 3
     - Feb 16
     - L3: Python Fundamentals, Part II
     - :assignment:`Assignment 1 posted`
   * - Week 4
     - Feb 23
     - L4: Functions, Part I
     - :quiz:`Quiz 1`
   * - Week 5
     - Mar 2
     - L5: Functions, Part II
     - :assignment:`Assignment 1 due`
   * - Week 6
     - Mar 9
     - L6: NumPy and Matplotlib for Robotics
     - :assignment:`Assignment 2 posted`
   * - Week 7
     - Mar 16
     - :no-class:`No class (Spring Break)`
     -
   * - Week 8
     - Mar 23
     - L7: Object-Oriented Programming, Part I
     - :quiz:`Quiz 2`
   * - Week 9
     - Mar 30
     - L8: Object-Oriented Programming, Part II
     - :assignment:`Assignment 2 due`
   * - Week 10
     - Apr 6
     - L9: ROS 2 Foundations
     - | :quiz:`Quiz 3`
       | :assignment:`Team Project 1 posted`
   * - Week 11
     - Apr 13
     - L10: Launch Files, Namespaces, Remapping, and Executors
     -
   * - Week 12
     - Apr 20
     - L11: Parameters, Custom Interfaces, Services, and Actions
     - :assignment:`Team Project 1 due, Team Project 2 posted`
   * - Week 13
     - Apr 27
     - L12: Coordinate Frames, TF2, and Mobile Robot Control
     - :quiz:`Quiz 4`
   * - Week 14
     - May 4
     - L13: Mapping and Navigation
     - :assignment:`Team Project 2 due, Final Project posted`
   * - Week 15
     - May 11
     - L14: Behavior Trees
     - :quiz:`Quiz 5`
   * - Finals week
     - May 18
     - No class
     - :assignment:`Final Project due`

.. note::

   The Final Project is due **Tuesday, May 18, 2027**, one week after the
   last lecture. Final exams run
   **May 13 to 20, 2027**, and the course has no final exam.
