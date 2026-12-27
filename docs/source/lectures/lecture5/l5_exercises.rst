====================================================
L5: Python Exercises
====================================================

Four exercises on Lecture 5. Exercises 1 to 3 are done in class, and
Exercise 4 is for after class. Write each program in the ``lecture5/``
folder of the course repository and run it in the course environment, for
example ``uv run lecture5/ex1_values.py``.

.. note::

   Try each exercise before you open its solution. Every output in a
   solution was printed by running the solution program.


----


.. dropdown:: Exercise 1: Recursion, Lambdas, and Closures (In Class)
    :icon: gear
    :class-container: sd-border-primary
    :class-title: sd-font-weight-bold

    **Goal**

    Write a recursive function with a base case, a sort key as a lambda,
    and a closure that keeps state between calls.

    **Tasks**

    .. code-block:: python

       # 1. With recursion, write sum_digits(n) for an int n >= 0:
       #    sum_digits(605) is 6 + 0 + 5 = 11. Add type hints.
       #    Hint: n % 10 is the last digit; n // 10 is the rest.

       # 2. Sort these robots by battery, highest first, with a lambda.
       #    (Values chosen for this exercise.)
       robots = [("rosbot_01", 87), ("rosbot_02", 15), ("rosbot_03", 52)]

       # 3. Write make_accumulator(start), which returns a function.
       #    Each call of that function adds its argument to a running
       #    total and returns the total. With acc = make_accumulator(100),
       #    acc(10) gives 110, then acc(20) gives 130.

    .. dropdown:: Solution
        :class-container: sd-border-success

        .. code: exercises/ex1_values.py all

        .. code-block:: python

           # 1. The sum of the digits of n, with recursion
           def sum_digits(n: int) -> int:
               if n < 10:  # Base case: one digit
                   return n
               return n % 10 + sum_digits(n // 10)  # Last digit + the rest


           print(sum_digits(605), sum_digits(7), sum_digits(1234))

           # 2. Robots sorted by battery, highest first (chosen for this exercise)
           robots = [("rosbot_01", 87), ("rosbot_02", 15), ("rosbot_03", 52)]
           print(sorted(robots, key=lambda r: r[1], reverse=True))


           # 3. A running total kept in a closure
           def make_accumulator(start: float):
               total = start

               def add(amount: float) -> float:
                   nonlocal total
                   total += amount
                   return total

               return add


           acc = make_accumulator(100)
           print(acc(10), acc(20))
           other = make_accumulator(0)
           print(other(5), acc(0))

        .. output: exercises/ex1_values.txt all

        .. code-block:: text

           11 7 10
           [('rosbot_01', 87), ('rosbot_03', 52), ('rosbot_02', 15)]
           110 130
           5 130

        1. The base case is a single digit, ``n < 10``. Otherwise the
           function adds the last digit to the sum of the rest. For 605:
           5 + sum_digits(60); 60 gives 0 + sum_digits(6); 6 is the base
           case. So 5 + 0 + 6 = 11. For 1234: 4 + 3 + 2 + 1 = 10.
        2. ``key=lambda r: r[1]`` sorts by the battery, and
           ``reverse=True`` puts the highest first: 87, 52, 15.
        3. ``total`` lives in the closure's cell, and ``nonlocal total``
           lets ``add()`` change it: 100 + 10 = 110, then 110 + 20 = 130.
           ``other`` is a second accumulator with its own cell, so
           ``other(5)`` gives 5 and ``acc(0)`` still gives 130.


.. dropdown:: Exercise 2: Two Decorators for a Range Reading (In Class)
    :icon: gear
    :class-container: sd-border-primary
    :class-title: sd-font-weight-bold

    **Goal**

    Write a decorator, a function that makes a decorator, and apply both
    to one function.

    **Tasks**

    .. code-block:: python

       # 1. Write a decorator count_calls. Its wrapper adds 1 to
       #    wrapper.calls, then calls the function. Before it returns
       #    wrapper, count_calls sets wrapper.calls = 0.
       # 2. Write clamp(low, high), which makes a decorator: the wrapper
       #    returns the function's result, limited to low to high.
       # 3. Use functools.wraps in both wrappers.
       # 4. Decorate read_range(raw_cm), which returns raw_cm / 100
       #    (centimeters to meters), with @count_calls on the first line
       #    and @clamp(0.1, 12.0) on the second.
       # Test: print read_range(250), read_range(5), read_range(2000),
       #   then read_range.calls and read_range.__name__.

    A function is an object, so a wrapper can have an attribute:
    ``wrapper.calls = 0``. The limits 0.1 m and 12.0 m are chosen for
    this exercise.

    .. dropdown:: Solution
        :class-container: sd-border-success

        .. code: exercises/ex2_decorators.py all

        .. code-block:: python

           import functools


           def count_calls(func):
               """Count the calls of func in wrapper.calls."""

               @functools.wraps(func)
               def wrapper(*args, **kwargs):
                   wrapper.calls += 1
                   return func(*args, **kwargs)

               wrapper.calls = 0
               return wrapper


           def clamp(low, high):
               """Make a decorator that limits a result to low to high."""

               def decorator(func):
                   @functools.wraps(func)
                   def wrapper(*args, **kwargs):
                       return min(max(func(*args, **kwargs), low), high)

                   return wrapper

               return decorator


           @count_calls
           @clamp(0.1, 12.0)
           def read_range(raw_cm):
               """Convert a raw reading in centimeters to meters."""
               return raw_cm / 100


           print(read_range(250), read_range(5), read_range(2000))
           print(read_range.calls, read_range.__name__, read_range.__doc__)

        .. output: exercises/ex2_decorators.txt all

        .. code-block:: text

           2.5 0.1 12.0
           3 read_range Convert a raw reading in centimeters to meters.

        1. The two ``@`` lines run from the bottom up:
           ``read_range = count_calls(clamp(0.1, 12.0)(read_range))``.
           Each call goes through the counting wrapper, then the
           clamping wrapper, then the original function.
        2. 250 cm is 2.5 m, inside the limits. 5 cm is 0.05 m, below
           0.1 m, so the result is 0.1. 2000 cm is 20.0 m, above 12.0 m,
           so the result is 12.0.
        3. ``read_range.calls`` is 3: the three calls. The name and the
           docstring are ``read_range``'s, because both wrappers use
           ``functools.wraps``.
        4. ``wrapper.calls += 1`` reads and assigns an attribute of the
           function object. It needs no ``nonlocal``: the name
           ``wrapper`` is only read, from the enclosing call.


.. dropdown:: Exercise 3: Putting It All Together (In Class)
    :icon: gear
    :class-container: sd-border-primary
    :class-title: sd-font-weight-bold

    **Goal**

    Use the whole lecture in one pipeline: a decorator, a closure,
    ``functools.partial`` and two lambdas.

    **Tasks**

    .. code-block:: python

       scan = [2.5, 0.0, 14.0, 0.9, 3.1, 0.3]  # meters, chosen
       # 1. Write log_call, a decorator with functools.wraps:
       #    it prints "Calling NAME", then returns the result.
       # 2. Write make_limit(max_m). It returns a function
       #    is_near(r) that is True when r < max_m.
       # 3. Write scale(value, factor). With functools.partial,
       #    make to_cm from it with factor=100.
       # 4. Write near_report(readings, is_near), with @log_call:
       #    keep the readings from 0.12 to 12.0 m (filter, lambda),
       #    keep the near ones, sort them with the farthest first
       #    (sorted, key=lambda), and return them in centimeters.
       # 5. Print near_report(scan, make_limit(1.0)), then
       #    near_report.__name__.

    The readings and the limit of 1.0 m are chosen for this exercise.
    The valid range, 0.12 to 12.0 m, is the lidar's from Lecture 2.

    .. dropdown:: Solution
        :class-container: sd-border-success

        .. code: exercises/ex3_together.py all

        .. code-block:: python

           import functools
           from functools import partial

           scan = [2.5, 0.0, 14.0, 0.9, 3.1, 0.3]  # Readings in meters, chosen for this exercise


           # 1. A decorator that prints the name of the function it wraps
           def log_call(func):
               @functools.wraps(func)
               def wrapper(*args, **kwargs):
                   print(f"Calling {func.__name__}")
                   return func(*args, **kwargs)

               return wrapper


           # 2. A closure: make_limit(max_m) returns a function that tests r < max_m
           def make_limit(max_m):
               def is_near(r):
                   return r < max_m

               return is_near


           # 3. A partial that fixes the factor of scale(), meters to centimeters
           def scale(value, factor):
               return value * factor


           to_cm = partial(scale, factor=100)


           # 4. The pipeline: keep the valid readings (0.12 to 12.0 m), keep the
           #    near ones, sort the farthest first, and convert to centimeters
           @log_call
           def near_report(readings, is_near):
               valid = filter(lambda r: 0.12 <= r <= 12.0, readings)
               near = sorted((r for r in valid if is_near(r)), key=lambda r: -r)
               return [to_cm(r) for r in near]


           # 5. Run it with a limit of 1.0 m
           print(near_report(scan, make_limit(1.0)))
           print(near_report.__name__)

        .. output: exercises/ex3_together.txt all

        .. code-block:: text

           Calling near_report
           [90.0, 30.0]
           near_report

        1. ``log_call`` is a decorator: ``@log_call`` above
           ``near_report`` runs ``near_report = log_call(near_report)``.
           The wrapper prints ``Calling near_report`` before each call,
           and ``functools.wraps`` keeps the name, so the last line prints
           ``near_report``.
        2. ``make_limit(1.0)`` returns ``is_near``, a closure that keeps
           ``max_m``. ``near_report`` calls it as a callback, once for each
           valid reading.
        3. ``partial(scale, factor=100)`` is a callable that takes the
           value only: ``to_cm(0.9)`` is 90.0.
        4. The lambda in ``filter`` drops 0.0 and 14.0, which are outside
           0.12 to 12.0 m. Of the four readings left (2.5, 0.9, 3.1, 0.3),
           ``is_near`` keeps 0.9 and 0.3. The key ``lambda r: -r`` sorts the
           farthest first: 0.9, then 0.3.
        5. In centimeters: ``[90.0, 30.0]``.


.. dropdown:: Exercise 4: Callbacks for Two Robots (After Class)
    :icon: gear
    :class-container: sd-border-primary
    :class-title: sd-font-weight-bold

    **Goal**

    Use several sections of the lecture in one program: callbacks, a
    function factory, ``functools.partial``, and a closure.

    **Tasks**

    .. code-block:: python

       # 1. Write subscribe(topic, callback) and publish(topic, msg),
       #    as in the lecture.
       # 2. Write make_filter(min_m, max_m). It returns a function that
       #    keeps the readings of a scan from min_m to max_m.
       # 3. Write report(robot, scan). It prints the robot's name, the
       #    number of valid readings (0.12 to 12.0 m), and the nearest
       #    one (None when there is none). Subscribe it to
       #    "/robot_1/scan" and "/robot_2/scan" with functools.partial.
       # 4. With a closure, count the scans published on both topics.
       # 5. Publish these scans, in this order, then print the count
       #    (values chosen for this exercise):
       #    "/robot_1/scan": [2.5, 0.0, 3.1]
       #    "/robot_2/scan": [14.0, 0.9, 0.3]
       #    "/robot_1/scan": [0.05, 13.0]

    .. dropdown:: Solution
        :class-container: sd-border-success

        .. code: exercises/ex4_pipeline.py all

        .. code-block:: python

           from functools import partial

           subscribers = {}


           # 1. subscribe() and publish()
           def subscribe(topic, callback):
               if topic not in subscribers:
                   subscribers[topic] = []
               subscribers[topic].append(callback)


           def publish(topic, msg):
               for callback in subscribers.get(topic, []):
                   callback(msg)


           # 2. A factory for range filters
           def make_filter(min_m, max_m):
               def keep_valid(scan):
                   return [r for r in scan if min_m <= r <= max_m]

               return keep_valid


           lidar_filter = make_filter(0.12, 12.0)


           # 3. One callback, two robots, with partial
           def report(robot, scan):
               valid = lidar_filter(scan)
               nearest = min(valid) if valid else None
               print(f"{robot}: {len(valid)} valid, nearest {nearest}")


           subscribe("/robot_1/scan", partial(report, "robot_1"))
           subscribe("/robot_2/scan", partial(report, "robot_2"))


           # 4. A closure that counts every scan published
           def make_counter():
               count = 0

               def increment(_scan):
                   nonlocal count
                   count += 1

               def total():
                   return count

               return increment, total


           on_any_scan, scans_seen = make_counter()
           subscribe("/robot_1/scan", on_any_scan)
           subscribe("/robot_2/scan", on_any_scan)

           # 5. Publish (scans chosen for this exercise)
           publish("/robot_1/scan", [2.5, 0.0, 3.1])
           publish("/robot_2/scan", [14.0, 0.9, 0.3])
           publish("/robot_1/scan", [0.05, 13.0])
           print("scans published:", scans_seen())

        .. output: exercises/ex4_pipeline.txt all

        .. code-block:: text

           robot_1: 2 valid, nearest 2.5
           robot_2: 2 valid, nearest 0.3
           robot_1: 0 valid, nearest None
           scans published: 3

        - ``make_filter(0.12, 12.0)`` returns a closure that keeps
          ``min_m`` and ``max_m``.
        - ``partial(report, "robot_1")`` fills in the name; ``publish()``
          adds the scan.
        - ``make_counter()`` returns two functions that share one cell:
          ``on_any_scan`` adds 1, ``scans_seen`` reads the count. Both
          topics subscribe ``on_any_scan``, so the count is 3.
        - The first scan keeps 2.5 and 3.1 (``0.0`` is below 0.12 m); the
          second keeps 0.9 and 0.3 (``14.0`` is above 12.0 m); the third
          keeps nothing, so its nearest is ``None``.
