====================================================
L4: Python Exercises
====================================================

Five exercises on Lecture 4. Exercises 1 to 4 are the exercises
from the slides. Exercise 5 is for after class. Run every program inside the course environment.

.. note::

   Try each exercise before you open its solution. Every output in a
   solution was printed by running the solution program.


----


.. dropdown:: Exercise 1: Functions and Arguments
    :icon: gear
    :class-container: sd-border-primary
    :class-title: sd-font-weight-bold

    **Goal**

    Write functions with docstrings, default values, keyword arguments,
    and ``*args``, and unpack a list into a call.

    **Tasks**

    .. code-block:: python

       # Scans in meters (chosen for this exercise)
       scans = [[2.5, 0.0, 3.1], [14.0, 0.9], [0.05, 13.0]]

       # 1. Write mean_range(scan): the mean of the readings from 0.12
       #    to 12.0 m, or None when there is none. Give it a docstring.
       #    Call it on scans[0] and on scans[2].
       # 2. Make the limits parameters with defaults, min_m=0.12 and
       #    max_m=12.0. Call it on [3.5, 0.01, 4.2] for a sonar that
       #    reads 0.02 to 4.0 m, with keyword arguments.
       # 3. Write summarize(*scans): a list with one (nearest, farthest)
       #    tuple per scan. Call it with two scans.
       # 4. Call summarize() once more, with the list scans unpacked by *.

    .. dropdown:: Solution
        :class-container: sd-border-success

        .. code: exercises/ex1_functions.py all

        .. code-block:: python

           # Scans in meters (chosen for this exercise)
           scans = [[2.5, 0.0, 3.1], [14.0, 0.9], [0.05, 13.0]]


           # 1 and 2. The mean of the valid readings, or None
           def mean_range(scan, min_m=0.12, max_m=12.0):
               """Return the mean of the readings in [min_m, max_m], or None."""
               valid = [r for r in scan if min_m <= r <= max_m]
               if not valid:
                   return None
               return sum(valid) / len(valid)


           print(mean_range(scans[0]))
           print(mean_range(scans[2]))
           print(mean_range([3.5, 0.01, 4.2], min_m=0.02, max_m=4.0))


           # 3. One (nearest, farthest) tuple per scan
           def summarize(*scans):
               """Return a list of (nearest, farthest) tuples, one per scan."""
               return [(min(s), max(s)) for s in scans]


           print(summarize([2.5, 0.9], [1.2]))

           # 4. The list of scans, unpacked with *
           print(summarize(*scans))

        .. output: exercises/ex1_functions.txt all

        .. code-block:: text

           2.8
           None
           3.5
           [(0.9, 2.5), (1.2, 1.2)]
           [(0.0, 3.1), (0.9, 14.0), (0.05, 13.0)]

        1. ``scans[0]`` has two valid readings, 2.5 and 3.1:
           2.5 + 3.1 = 5.6, and 5.6 / 2 = 2.8. ``scans[2]`` has none
           (0.05 is below 0.12 and 13.0 is above 12.0), so the function
           returns ``None``.
        2. For the sonar, only 3.5 is from 0.02 to 4.0 m (0.01 is below,
           4.2 is above), so the mean is 3.5. The keyword arguments make
           the call say which limit is which.
        3. ``*scans`` collects the two lists in a tuple; the comprehension
           makes one ``(min, max)`` tuple per list. These are the raw
           readings: ``summarize()`` does not filter invalid ones, so
           ``0.0`` and ``14.0`` appear in task 4.
        4. ``summarize(*scans)`` passes the three lists as three
           positional arguments, the same as
           ``summarize(scans[0], scans[1], scans[2])``.


.. dropdown:: Exercise 2: Scopes and Pass-by-Assignment
    :icon: gear
    :class-container: sd-border-primary
    :class-title: sd-font-weight-bold

    **Goal**

    Predict what a call does to the caller's objects, and which name each
    assignment changes.

    **Tasks**

    Part A: predict the two printed lines, then run.

    .. code-block:: python

       def edit(route, sensors, battery_pct):
           route.append((3.0, 1.0))
           route[0] = (0.5, 0.0)
           route = [(9.0, 9.0)]
           sensors = ["sonar"]
           battery_pct += 5
           return battery_pct


       route = [(0.0, 0.0), (1.0, 0.5)]
       sensors = ["lidar", "imu"]
       battery_pct = 50
       print(edit(route, sensors, battery_pct))
       print(route, sensors, battery_pct)

    Part B: predict the three printed lines, then run.

    .. code-block:: python

       a = 1
       b = 1


       def outer():
           a = 2
           b = 2

           def inner():
               global b
               b = 3
               a = 3
               print("inner:", a, b)

           inner()
           print("outer:", a, b)


       outer()
       print("module:", a, b)

    Part C: change one line of ``inner()`` so that ``outer()`` prints
    ``b`` as 3 and the module's ``b`` stays 1. Start again from ``a = 1``
    and ``b = 1``, then predict the three lines.

    .. dropdown:: Solution
        :class-container: sd-border-success

        .. code: exercises/ex2_scopes.py all

        .. code-block:: python

           # Part A: predict, then run
           def edit(route, sensors, battery_pct):
               route.append((3.0, 1.0))
               route[0] = (0.5, 0.0)
               route = [(9.0, 9.0)]
               sensors = ["sonar"]
               battery_pct += 5
               return battery_pct


           route = [(0.0, 0.0), (1.0, 0.5)]
           sensors = ["lidar", "imu"]
           battery_pct = 50
           print(edit(route, sensors, battery_pct))
           print(route, sensors, battery_pct)

           # Part B: predict, then run
           a = 1
           b = 1


           def outer():
               a = 2
               b = 2

               def inner():
                   global b
                   b = 3
                   a = 3
                   print("inner:", a, b)

               inner()
               print("outer:", a, b)


           outer()
           print("module:", a, b)


           # Part C: nonlocal b instead of global b, from a = 1 and b = 1 again
           a = 1
           b = 1


           def outer():
               a = 2
               b = 2

               def inner():
                   nonlocal b
                   b = 3
                   a = 3
                   print("inner:", a, b)

               inner()
               print("outer:", a, b)


           outer()
           print("module:", a, b)

        .. output: exercises/ex2_scopes.txt all

        .. code-block:: text

           55
           [(0.5, 0.0), (1.0, 0.5), (3.0, 1.0)] ['lidar', 'imu'] 50
           inner: 3 3
           outer: 2 2
           module: 1 3
           inner: 3 3
           outer: 2 3
           module: 1 1

        **Part A.**

        - ``route.append(...)`` and ``route[0] = ...`` change the
          caller's list: the parameter refers to it. The list ends as
          ``[(0.5, 0.0), (1.0, 0.5), (3.0, 1.0)]``.
        - ``route = [(9.0, 9.0)]`` and ``sensors = ["sonar"]`` only bind
          the call's names to new lists; the caller sees neither. Ruff
          flags only ``sensors = ["sonar"]``, as F841: the function never
          reads ``sensors``. It does read ``route`` (``route.append``), and
          Ruff does not flag ``route = [(9.0, 9.0)]``, even though that new
          list is never used.
        - ``battery_pct += 5`` makes a new int, 50 + 5 = 55, bound to the
          call's name. The call returns 55; the module's ``battery_pct``
          stays 50.

        **Part B.**

        - ``global b`` makes ``b`` in ``inner()`` the module's ``b``, so
          ``b = 3`` changes the module's ``b`` from 1 to 3.
        - ``a = 3`` makes a local ``a`` in ``inner()``; ``outer()``'s
          ``a`` and ``b`` stay 2.
        - So: ``inner: 3 3``, ``outer: 2 2``, ``module: 1 3``.

        **Part C.** ``nonlocal b`` instead of ``global b`` makes ``b`` the
        name of ``outer()``: ``outer: 2 3`` and ``module: 1 1``.


.. dropdown:: Exercise 3: Type Hints and Recursion
    :icon: gear
    :class-container: sd-border-primary
    :class-title: sd-font-weight-bold

    **Goal**

    Add type hints to a function, and write two functions with
    recursion: a base case, and a recursive case on a smaller problem.

    **Tasks**

    .. code-block:: python

       # 1. Add type hints. The function returns the index of the first
       #    reading below limit, or None.
       def first_below(scan, limit):
           for i, r in enumerate(scan):
               if r < limit:
                   return i
           return None

       # 2. With recursion, write count_down(n): count_down(3) is
       #    [3, 2, 1, 0]. Add type hints.

       # 3. With recursion, write path_length(points), the length of the
       #    path through a list of (x, y) points. For
       #    [(0.0, 0.0), (3.0, 4.0), (3.0, 6.0)] it is 5.0 + 2.0.
       #    Hint: math.dist(p, q) is the distance between two points.
       #    The base case is fewer than two points.

    .. dropdown:: Solution
        :class-container: sd-border-success

        .. code: exercises/ex3_hints.py all

        .. code-block:: python

           import math


           # 1. The index of the first reading below limit, or None (chosen readings)
           def first_below(scan: list[float], limit: float) -> int | None:
               for i, r in enumerate(scan):
                   if r < limit:
                       return i
               return None


           print(first_below([2.5, 0.4, 3.1], 0.5), first_below([2.5, 3.1], 0.5))


           # 2. A countdown, with recursion
           def count_down(n: int) -> list[int]:
               if n == 0:  # Base case
                   return [0]
               return [n] + count_down(n - 1)  # n, then the countdown from n - 1


           print(count_down(3))


           # 3. The length of the path through the points, with recursion
           def path_length(points: list[tuple[float, float]]) -> float:
               if len(points) < 2:  # Base case: no leg left
                   return 0.0
               return math.dist(points[0], points[1]) + path_length(points[1:])


           print(path_length([(0.0, 0.0), (3.0, 4.0), (3.0, 6.0)]))
           print(path_length([(1.0, 1.0)]))

        .. output: exercises/ex3_hints.txt all

        .. code-block:: text

           1 None
           [3, 2, 1, 0]
           7.0
           0.0

        1. ``int | None`` says that the function returns an index or
           ``None``. The first scan has 0.4 at index 1, which is below
           0.5. The second scan has no reading below 0.5, so the loop
           ends and the function returns ``None``.
        2. The base case is ``n == 0``: it returns ``[0]`` and makes no
           call. Otherwise the function returns ``[n]`` followed by the
           countdown from ``n - 1``.
        3. The base case is fewer than two points: no leg is left, so
           the length is 0.0. Otherwise the function adds the first leg
           to the length of the path from the second point on. For the
           three points: 5.0 (from (0, 0) to (3, 4)) + 2.0 (from (3, 4)
           to (3, 6)) = 7.0.


.. dropdown:: Exercise 4: A Patrol Report
    :icon: gear
    :class-container: sd-border-primary
    :class-title: sd-font-weight-bold

    **Goal**

    Use the whole lecture in one program: type hints, a docstring,
    default values, a function that does not change its argument,
    recursion, ``**kwargs``, and ``nonlocal``.

    **Tasks**

    .. code-block:: python

       # Readings in meters (chosen for this exercise)
       scans = {
           "rosbot_01": [2.5, 0.0, 3.1],
           "rosbot_02": [14.0, 0.9],
           "rosbot_03": [],
       }

       # 1. Write valid(scan, min_m=0.12, max_m=12.0): a new list of the
       #    readings from min_m to max_m. Add hints and a docstring.
       #    Print its result for rosbot_01, then the original list: it
       #    must not change.
       # 2. Write nearest(scan), with valid: the nearest valid reading,
       #    or None. Print it for rosbot_01 and rosbot_03.
       # 3. Write count_valid(scan) with recursion: how many valid
       #    readings. The base case is an empty list. Print it for
       #    rosbot_01 and rosbot_02.
       # 4. Write report(**scans_by_robot). It returns a list with one
       #    (name, nearest, count) tuple per robot, and the number of
       #    tuples it made. An inner function makes each tuple and
       #    counts them with nonlocal. Call report(**scans) and print
       #    one line for each robot and the count.

    .. dropdown:: Solution
        :class-container: sd-border-success

        .. code: exercises/ex4_patrol.py all

        .. code-block:: python

           # Readings in meters (chosen for this exercise)
           scans = {
               "rosbot_01": [2.5, 0.0, 3.1],
               "rosbot_02": [14.0, 0.9],
               "rosbot_03": [],
           }


           # 1. The valid readings, as a new list
           def valid(scan: list[float], min_m: float = 0.12, max_m: float = 12.0) -> list[float]:
               """Return the readings from min_m to max_m, in a new list.

               Args:
                   scan: The readings, in meters. The list is not changed.
                   min_m: The smallest valid reading.
                   max_m: The largest valid reading.

               Returns:
                   A new list of the valid readings.
               """
               return [r for r in scan if min_m <= r <= max_m]


           raw = scans["rosbot_01"]
           print(valid(raw), raw)


           # 2. The nearest valid reading, or None
           def nearest(scan: list[float]) -> float | None:
               """Return the nearest valid reading, or None when there is none."""
               ok = valid(scan)
               return min(ok) if ok else None


           print(nearest(raw), nearest(scans["rosbot_03"]))


           # 3. How many valid readings, with recursion
           def count_valid(scan: list[float]) -> int:
               """Return the number of valid readings in scan."""
               if not scan:  # Base case: no reading left
                   return 0
               first = 1 if valid(scan[:1]) else 0
               return first + count_valid(scan[1:])


           print(count_valid(raw), count_valid(scans["rosbot_02"]))


           # 4. One row for each robot, and the number of rows made
           def report(**scans_by_robot: list[float]) -> tuple[list[tuple], int]:
               """Return one (name, nearest, count) row per robot, and the row count."""
               made = 0

               def row(name: str, scan: list[float]) -> tuple:
                   nonlocal made
                   made += 1
                   return name, nearest(scan), count_valid(scan)

               rows = [row(name, scan) for name, scan in scans_by_robot.items()]
               return rows, made


           rows, made = report(**scans)
           for name, near, count in rows:
               print(f"{name}: nearest {near}, {count} valid")
           print("rows made:", made)

        .. output: exercises/ex4_patrol.txt all

        .. code-block:: text

           [2.5, 3.1] [2.5, 0.0, 3.1]
           2.5 None
           2 1
           rosbot_01: nearest 2.5, 2 valid
           rosbot_02: nearest 0.9, 1 valid
           rosbot_03: nearest None, 0 valid
           rows made: 3

        1. The comprehension makes a new list, so ``valid(raw)`` gives
           ``[2.5, 3.1]`` and ``raw`` still holds ``[2.5, 0.0, 3.1]``:
           0.0 is below 0.12.
        2. ``min(ok) if ok else None`` returns ``None`` for
           ``rosbot_03``, which has no reading.
        3. The recursive case counts the first reading (1 or 0) and
           calls ``count_valid`` on the rest, ``scan[1:]``. The base case
           is the empty list, with no reading left to count.
           ``rosbot_01`` has 2 valid readings. ``rosbot_02`` has 1: 14.0
           is above 12.0.
        4. ``**scans_by_robot`` collects the keyword arguments in a
           dictionary. The call ``report(**scans)`` spreads the
           dictionary of this lecture's scans into one keyword argument for
           each robot. ``nonlocal made`` lets the inner function
           change the counter of ``report``: it counts 3 tuples.


.. dropdown:: Exercise 5: Statistics and a New List (After Class)
    :icon: gear
    :class-container: sd-border-primary
    :class-title: sd-font-weight-bold

    **Goal**

    Practice ``*args``, a returned tuple that may be ``None``, unpacking
    into a call, and a function that returns a new list.

    **Tasks**

    .. code-block:: python

       # 1. Write stats(*readings): a tuple (smallest, largest, mean),
       #    or None when there is no reading. Add hints and a
       #    docstring. Unpack stats(2.5, 0.9, 3.1) and print the three
       #    values, the mean with 2 decimals.
       # 2. Call stats(*[1.0, 2.0]) and stats().
       # 3. Write to_cm(scan, factor=100.0): a new list with every
       #    reading times factor. Print the result and the original
       #    list.

    .. dropdown:: Solution
        :class-container: sd-border-success

        .. code: exercises/ex5_stats.py all

        .. code-block:: python

           # 1. The smallest, the largest and the mean of the readings, or None
           def stats(*readings: float) -> tuple[float, float, float] | None:
               """Return (smallest, largest, mean) of the readings, or None."""
               if not readings:
                   return None
               return min(readings), max(readings), sum(readings) / len(readings)


           low, high, mean = stats(2.5, 0.9, 3.1)
           print(low, high, f"{mean:.2f}")

           # 2. A list unpacked with *, and no reading at all
           print(stats(*[1.0, 2.0]))
           print(stats())


           # 3. A new list in centimeters: the caller's list is not changed
           def to_cm(scan: list[float], factor: float = 100.0) -> list[float]:
               """Return a new list with every reading times factor."""
               return [r * factor for r in scan]


           ranges_m = [2.5, 0.9, 3.1]
           print(to_cm(ranges_m), ranges_m)

        .. output: exercises/ex5_stats.txt all

        .. code-block:: text

           0.9 3.1 2.17
           (1.0, 2.0, 1.5)
           None
           [250.0, 90.0, 310.0] [2.5, 0.9, 3.1]

        1. ``*readings`` collects the three readings in a tuple. The
           smallest is 0.9, the largest 3.1, and the mean is
           6.5 / 3 = 2.17 with 2 decimals.
        2. ``stats(*[1.0, 2.0])`` passes the two items as two
           arguments: ``(1.0, 2.0, 1.5)``. With no argument the tuple is
           empty, so the function returns ``None``.
        3. The comprehension makes a new list, in centimeters. The
           original list is not changed.
