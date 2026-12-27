====================================================
L8: Python Exercises
====================================================

Two exercises on Lecture 8, and an optional one. Exercise 1 is done in
class, and Exercise 2 is for after class. Write each program in the
``lecture8/`` folder of the course repository. Both import from the
``robotics_competition`` package: run them from the ``lecture8/`` folder
(``uv run ex1_drone.py``), so Python finds the package next to them.

The optional exercise practices ``__slots__``, which the lecture does not
cover: it sits in the "More detail" box at the end of this page, after
what you need to read for it.

.. note::

   Try each exercise before you open its solution. Every output in a
   solution was printed by running the solution program.


----


.. dropdown:: Exercise 1: A Drone Joins a Team
    :icon: gear
    :class-container: sd-border-primary
    :class-title: sd-font-weight-bold

    **Goal**

    Write a subclass of the competition's ``Robot`` with ``super()``,
    replace a class attribute and a method, and see polymorphism in a
    team of three kinds of robot.

    **Tasks**

    .. code-block:: python

       # Import from robotics_competition: run this file from lecture8/.
       # 1. Write Drone(Robot). It uses 4% of the battery per minute.
       #    __init__ takes name, battery (default 100), and max_altitude_m
       #    (default 30.0), and calls super().__init__.
       # 2. Override __str__: Robot's text, then " up to 30.0 m".
       # 3. Make Team("Gamma") with Drone("Wasp"), Scout("Kit"), and
       #    Hauler("Mule", 40).
       # 4. Assign Task("survey roof", "high", 20), then
       #    Task("move pallet", "low", 10). After each, print the task's
       #    name, the result, and the score. Then print each robot, and
       #    whether it is a Robot.

    Predict the results before you run the program. The drain rate and
    the tasks are chosen for this exercise.

    .. dropdown:: Solution
        :class-container: sd-border-success

        .. code: exercises/ex1_drone.py all

        .. code-block:: python

           from robotics_competition.hauler import Hauler
           from robotics_competition.robot import Robot
           from robotics_competition.scout import Scout
           from robotics_competition.task import Task
           from robotics_competition.team import Team


           class Drone(Robot):
               """A flying robot: 4% of the battery per minute."""

               DRAIN_PCT_PER_MIN = 4  # Chosen for this exercise

               def __init__(
                   self, name: str, battery: int = 100, max_altitude_m: float = 30.0
               ) -> None:
                   super().__init__(name, battery)
                   self.max_altitude_m = max_altitude_m

               def __str__(self) -> str:
                   return f"{super().__str__()} up to {self.max_altitude_m} m"


           gamma = Team("Gamma")
           for robot in [Drone("Wasp"), Scout("Kit"), Hauler("Mule", 40)]:
               gamma.add_robot(robot)
           for task in [Task("survey roof", "high", 20), Task("move pallet", "low", 10)]:
               print(task.name, gamma.assign(task), gamma.score)
           for robot in gamma:
               print(robot, isinstance(robot, Robot))

        .. output: exercises/ex1_drone.txt all

        .. code-block:: text

           survey roof True 3
           move pallet True 4
           Wasp [20%, active] up to 30.0 m True
           Kit [90%, active] True
           Mule [40%, active] carrying 120.0 kg True

        1. ``DRAIN_PCT_PER_MIN = 4`` in ``Drone`` replaces ``Robot``'s 2.
           ``Robot.perform_task()`` reads ``self.DRAIN_PCT_PER_MIN``, so
           it finds the drone's 4.
        2. Survey roof, 20 min: the drone goes first and uses
           20 × 4 = 80%. 100% becomes 20%: done, 3 points (high).
        3. Move pallet, 10 min: the drone would need 10 × 4 = 40%, more
           than its 20%, so it refuses. The scout uses 10 × 1 = 10%:
           100% becomes 90%, done, 1 point. Score: 3 + 1 = 4.
        4. The hauler did nothing and keeps 40%. ``print(robot)`` runs
           each class's own ``__str__``: the drone's and the hauler's add
           to ``Robot``'s text with ``super().__str__()``. All three are
           robots.


.. dropdown:: Exercise 2: An Arena for the Competition (After Class)
    :icon: gear
    :class-container: sd-border-primary
    :class-title: sd-font-weight-bold

    **Goal**

    Write the ``Arena`` class of Lecture 7's design: an aggregation of
    teams that runs a round of tasks and ranks the teams by score.

    **Tasks**

    .. code-block:: python

       # In lecture8/ex2_arena.py, next to robotics_competition/:
       # 1. Arena(name, width_m, height_m) keeps its size and a list of
       #    teams made outside it (aggregation).
       # 2. add_team(team) raises ValueError if the team is already in
       #    the arena.
       # 3. run_round(tasks) offers each task to each team, in order,
       #    until one team does it (Team.assign() returns True).
       # 4. ranking() returns (name, score) pairs, best score first.
       # Test: team Alpha with Robot("Basic", 20), team Beta with
       #   Scout("Kit"), in Arena("Hall A", 20.0, 10.0). Add Alpha twice
       #   (handle the error). Run a round of Task("deliver part",
       #   "critical", 5), Task("scan shelf", "high", 30), and
       #   Task("carry crate", "high", 8). Print the ranking.

    Predict the ranking before you run it. ``sorted()`` takes a ``key``
    function (Lecture 5) and ``reverse=True``.

    .. dropdown:: Solution
        :class-container: sd-border-success

        .. code: exercises/ex2_arena.py all

        .. code-block:: python

           from robotics_competition.robot import Robot
           from robotics_competition.scout import Scout
           from robotics_competition.task import Task
           from robotics_competition.team import Team


           class Arena:
               """An arena: its size, and the teams that compete in it."""

               def __init__(self, name: str, width_m: float, height_m: float):
                   self.name = name
                   self.width_m = width_m
                   self.height_m = height_m
                   self._teams: list[Team] = []  # Teams are made outside: aggregation

               def add_team(self, team: Team) -> None:
                   if team in self._teams:
                       raise ValueError(f"{team.name} is already in {self.name}")
                   self._teams.append(team)

               def run_round(self, tasks: list[Task]) -> None:
                   """Offer each task to each team, in order, until one does it."""
                   for task in tasks:
                       for team in self._teams:
                           if team.assign(task):
                               break

               def ranking(self) -> list[tuple[str, int]]:
                   """(name, score) of each team, best score first."""
                   scores = [(team.name, team.score) for team in self._teams]
                   return sorted(scores, key=lambda pair: pair[1], reverse=True)


           alpha = Team("Alpha")
           alpha.add_robot(Robot("Basic", 20))
           beta = Team("Beta")
           beta.add_robot(Scout("Kit"))
           hall = Arena("Hall A", 20.0, 10.0)
           hall.add_team(alpha)
           hall.add_team(beta)
           try:
               hall.add_team(alpha)
           except ValueError as err:
               print("ValueError", err)
           hall.run_round(
               [
                   Task("deliver part", "critical", 5),
                   Task("scan shelf", "high", 30),
                   Task("carry crate", "high", 8),
               ]
           )
           print(hall.ranking())

        .. output: exercises/ex2_arena.txt all

        .. code-block:: text

           ValueError Alpha is already in Hall A
           [('Beta', 6), ('Alpha', 5)]

        1. Deliver part, 5 min: Alpha's robot uses 5 × 2 = 10%. 20%
           becomes 10%, not below 10%, so it is still active: done,
           Alpha 5 points (critical).
        2. Scan shelf, 30 min: Alpha's robot would need 60% and has 10%.
           Beta's scout uses 30 × 1 = 30%: 100% becomes 70%, Beta 3
           points (high).
        3. Carry crate, 8 min: Alpha's robot would need 16%. Beta's scout
           uses 8%: 70% becomes 62%, Beta 3 + 3 = 6 points.
        4. The ranking puts Beta (6) before Alpha (5), although Alpha was
           added first.



.. dropdown:: More detail: slots, with an optional exercise
    :icon: book

    The lecture does not cover ``__slots__``: this box is reading for those who
    want it. The quiz does not test it, and the exercise at the end of the box is
    optional. ``__slots__`` lists the only attribute names an object can have,
    which also makes the object smaller.

    .. rubric:: ``__slots__`` lists the only attribute names an object can have

    .. code: lecture8/slots_demo.py all

    .. code-block:: python
       :caption: lecture8/slots_demo.py

       """__slots__ lists the only attribute names an object can have."""


       class Pose:
           __slots__ = ("theta", "x", "y")

           def __init__(self, x: float, y: float, theta: float = 0.0):
               self.x = x  # Meters
               self.y = y
               self.theta = theta  # Radians


       p = Pose(1.0, 2.0)  # Values chosen for this example
       p.x = 1.5  # A listed name: allowed
       try:
           p.thetta = 0.5  # Misspelled
       except AttributeError as err:
           print("AttributeError", err)
       print(p.x, p.theta, hasattr(p, "__dict__"))

    .. output: slots_demo.txt all

    .. code-block:: text

       AttributeError 'Pose' object has no attribute 'thetta'
       1.5 0.0 False

    - The reference: "Attempts to assign to an unlisted variable name raises
      ``AttributeError``." Lecture 7's misspelled ``batery`` made a new
      attribute; here ``thetta`` is refused.
    - The object has no ``__dict__``, so ``vars(p)`` raises ``TypeError``.

    .. rubric:: The memory of 100,000 poses, measured

    .. code: lecture8/slots_memory.py all

    .. code-block:: python
       :caption: lecture8/slots_memory.py

       """Memory used by 100,000 poses, with and without __slots__."""

       import tracemalloc
       from dataclasses import dataclass


       class Pose:
           def __init__(self, x: float, y: float, theta: float):
               self.x, self.y, self.theta = x, y, theta


       class SlotPose:
           __slots__ = ("theta", "x", "y")

           def __init__(self, x: float, y: float, theta: float):
               self.x, self.y, self.theta = x, y, theta


       @dataclass(slots=True)
       class DataPose:
           x: float
           y: float
           theta: float


       def bytes_per_pose(cls, ask_dict=False, n=100_000):
           """Bytes allocated per object (list included) to make n of them."""
           tracemalloc.start()
           poses = [cls(1.0, 2.0, 0.5) for _ in range(n)]
           if ask_dict:
               for pose in poses:
                   vars(pose)  # Asks each object for its __dict__
           used, _ = tracemalloc.get_traced_memory()
           tracemalloc.stop()
           del poses
           return used / n


       runs = [(Pose, False), (Pose, True), (SlotPose, False)]
       runs.append((DataPose, False))
       for cls, ask_dict in runs:
           # The smallest of 5 runs
           best = min(bytes_per_pose(cls, ask_dict) for _ in range(5))
           label = cls.__name__ + (" + vars()" if ask_dict else "")
           print(f"{label:16} {best:6.1f} bytes per pose")
       print(DataPose.__slots__)

    .. output: slots_memory.txt all

    .. code-block:: text

       Pose               96.0 bytes per pose
       Pose + vars()     160.0 bytes per pose
       SlotPose           64.0 bytes per pose
       DataPose           64.0 bytes per pose
       ('x', 'y', 'theta')

    The program was run three times, with the same numbers each time.

    - ``tracemalloc`` counts the bytes Python allocates between ``start()``
      and ``get_traced_memory()``. The count includes the list's 8-byte
      reference to each pose.
    - With slots, a pose takes 64 bytes instead of 96: 32 fewer, a third
      less. ``@dataclass(slots=True)`` writes ``__slots__`` for you: also 64.
    - A plain pose grows to 160 bytes once ``vars()`` asks for its
      ``__dict__``. `What's New in Python 3.11
      <https://docs.python.org/3.12/whatsnew/3.11.html#whatsnew311-faster-cpython-misc>`_:
      "Objects now require less memory due to lazily created object
      namespaces."

    When to use slots:

    - Many small objects of one class: poses, waypoints, readings. ROS 2
      message classes define ``__slots__`` (Lecture 7:
      ``Point.__slots__``).
    - A subclass without its own ``__slots__`` gets a ``__dict__`` back, and
      with it new attribute names.

    .. dropdown:: Optional exercise: A Frozen Waypoint with Slots
        :icon: gear
        :class-container: sd-border-primary
        :class-title: sd-font-weight-bold

        **Goal**

        Write a data class that checks its fields, cannot change, can go in
        a set, and has no ``__dict__``.

        **Tasks**

        .. code-block:: python

           # 1. Write a data class Waypoint with frozen=True and slots=True:
           #    label (str), x and y (floats, meters).
           # 2. __post_init__ raises ValueError if label is empty.
           # 3. Make a = Waypoint("A", 0.0, 0.0) and b = Waypoint("B", 3.0, 4.0).
           #    Put a, b, and a second Waypoint("A", 0.0, 0.0) in a set; print
           #    its length and whether a is in it.
           # 4. Try Waypoint("", 1.0, 1.0) and b.x = 5.0: handle each error and
           #    print its type and message.
           # 5. Print hasattr(b, "__dict__") and Waypoint.__slots__.
           # 6. Print the distance from a to b: math.dist((a.x, a.y), (b.x, b.y)).

        Import with ``from dataclasses import dataclass,
        FrozenInstanceError``. The coordinates are chosen for this exercise.

        .. dropdown:: Solution
            :class-container: sd-border-success

            .. code: exercises/ex_waypoint.py all

            .. code-block:: python

               import math
               from dataclasses import FrozenInstanceError, dataclass


               @dataclass(frozen=True, slots=True)
               class Waypoint:
                   """A named point on the arena floor, in meters."""

                   label: str
                   x: float
                   y: float

                   def __post_init__(self) -> None:
                       if not self.label:
                           raise ValueError("label must not be empty")


               a = Waypoint("A", 0.0, 0.0)
               b = Waypoint("B", 3.0, 4.0)
               route = {a, b, Waypoint("A", 0.0, 0.0)}  # The second A equals the first
               print(len(route), a in route)
               try:
                   Waypoint("", 1.0, 1.0)
               except ValueError as err:
                   print("ValueError", err)
               try:
                   b.x = 5.0
               except FrozenInstanceError as err:
                   print("FrozenInstanceError", err)
               print(hasattr(b, "__dict__"), Waypoint.__slots__)
               print(math.dist((a.x, a.y), (b.x, b.y)))

            .. output: exercises/ex_waypoint.txt all

            .. code-block:: text

               2 True
               ValueError label must not be empty
               FrozenInstanceError cannot assign to field 'x'
               False ('label', 'x', 'y')
               5.0

            1. ``frozen=True`` gives the class a ``__hash__``, so waypoints
               can go in a set. The second ``A`` equals the first (same
               fields), so the set has 2 items.
            2. ``__post_init__`` runs after the generated ``__init__`` has
               set the fields; ``not self.label`` is ``True`` for an empty
               string.
            3. ``slots=True`` writes ``__slots__`` from the fields, in their
               order, and the object has no ``__dict__``.
            4. From (0.0, 0.0) to (3.0, 4.0): the square root of 3.0² + 4.0²
               = 25.0 is 5.0 m.
