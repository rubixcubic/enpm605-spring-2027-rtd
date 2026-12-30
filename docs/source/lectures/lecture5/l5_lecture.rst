====================================================
Lecture
====================================================

Every program on this page is in the ``lecture5/`` folder of the
`course repository <https://github.com/rubixcubic/enpm605-spring-2027-python>`_.
Run each one from the root of the repository, for example:

.. code-block:: bash

   uv run lecture5/first_class_demo.py

Every output on this page was printed by running the program with the
course environment (CPython 3.12.3 on Ubuntu 24.04). In paths, ``...``
marks a path shortened to fit. The values in the examples (readings,
waypoints, battery levels, speeds) are chosen for the examples. Some
listings leave out a blank line of the file to save space.

A section called "Your Turn" shows a program and a question. Predict the
output first, then open the answer.


Functions as Values
====================================================

In Lecture 4 a parameter became a name for the caller's object. A
function is an object too, so a parameter can be a name for a function.
You can pass one, store one in a list or a dictionary, and return one.

Style 1, Imperative: Statements Change a Variable
-------------------------------------------------

A programming style is a way to organize a program. Here is one task,
written in three styles: the sum of the even numbers of
``nums = [1, 2, 3, 4, 5, 6]``. The values are chosen for this example.

.. code: lecture5/styles_demo.py 5-10

.. code-block:: python
   :caption: From lecture5/styles_demo.py

   # Imperative: statements change a variable, step by step
   total = 0
   for n in nums:
       if n % 2 == 0:
           total += n
   print(total)

.. output: styles_demo.txt 1

.. code-block:: text

   12

- The imperative style tells the computer what to do, step by step, and
  a variable changes as it goes. ``total`` starts at 0, the loop visits
  each number, and ``total`` grows by each even one. The output is 12,
  which is 2 + 4 + 6.
- This is the style of this course so far: the loops and branches of
  Lectures 2 and 3.

Style 2, Functional: Functions Applied to Values
------------------------------------------------

.. code: lecture5/styles_demo.py 13-18

.. code-block:: python
   :caption: From lecture5/styles_demo.py

   # Functional: functions applied to values
   def is_even(n):
       return n % 2 == 0


   print(sum(filter(is_even, nums)))

.. output: styles_demo.txt 2

.. code-block:: text

   12

- The functional style applies functions to values. ``is_even()`` is a
  test. ``filter()`` keeps the numbers for which the test is true, and
  ``sum()`` adds them. No variable changes. It prints 12 again.
- This is the style of this lecture: ``filter()``, ``map()``,
  ``key=``, lambdas, and callbacks.

Style 3, Object-Oriented: Data and Behavior in One Object
---------------------------------------------------------

.. code: lecture5/styles_demo.py 21-30

.. code-block:: python
   :caption: From lecture5/styles_demo.py

   # Object-oriented: data and behavior in one object (Lecture 7)
   class EvenSum:
       def __init__(self, numbers):
           self.numbers = numbers

       def total(self):
           return sum(n for n in self.numbers if n % 2 == 0)


   print(EvenSum(nums).total())

.. output: styles_demo.txt 3

.. code-block:: text

   12

- The object-oriented style puts the data and the code that works on it
  in one object. The class ``EvenSum`` holds the numbers and has a
  method that adds the even ones. It prints 12 too.
- You do not need to read this class yet: classes are Lectures 7 and
  8. Python lets you mix all three styles in one program, and robot
  code does. The ROS 2 nodes you write later are classes, with
  callbacks inside them, and loops inside the callbacks.

A Pure Function Changes Nothing Outside Itself
----------------------------------------------

.. code: lecture5/pure_demo.py 3-20

.. code-block:: python
   :caption: From lecture5/pure_demo.py

   ranges_m = [2.5, 14.0, 3.1]  # Values chosen for this example


   # Pure: it returns a new list and changes nothing else
   def clipped(scan, max_m):
       return [min(r, max_m) for r in scan]


   # Impure: it changes the list that the caller passed in
   def clip_in_place(scan, max_m):
       for i, r in enumerate(scan):
           if r > max_m:
               scan[i] = max_m


   print(clipped(ranges_m, 12.0), ranges_m)
   clip_in_place(ranges_m, 12.0)
   print(ranges_m)

.. output: pure_demo.txt 1-2

.. code-block:: text

   [2.5, 12.0, 3.1] [2.5, 14.0, 3.1]
   [2.5, 12.0, 3.1]

- A **pure function** returns the same result for the same arguments
  and changes nothing outside itself. Functional programmers like pure
  functions because they are easy to test and easy to predict.
- ``clipped()`` is pure: it returns a new list, and ``ranges_m`` is the
  same after the call. The first output line shows the new list and
  the old one.
- ``clip_in_place()`` is impure: it changes the list that the caller
  passed in, a side effect. It is :doc:`Lecture 4 <../lecture4/l4_lecture>`'s
  pair. The same name, ``ranges_m``, now holds 12.0 where it held 14.0.
- ``clip_in_place()`` returns nothing, so the only trace of its work is
  the changed list. Nothing is wrong with that, and robot code does it
  all the time. But you must know which kind of function you call.

Immutability: Make a New Object Instead of Changing One
-------------------------------------------------------

.. code: lecture5/pure_demo.py 22-26

.. code-block:: python
   :caption: From lecture5/pure_demo.py

   # Immutability: sorted() makes a new list, .sort() changes the list
   scan_m = [2.5, 12.0, 3.1]
   print(sorted(scan_m, reverse=True), scan_m)
   scan_m.sort(reverse=True)
   print(scan_m)

.. output: pure_demo.txt 3-4

.. code-block:: text

   [12.0, 3.1, 2.5] [2.5, 12.0, 3.1]
   [12.0, 3.1, 2.5]

- Immutable data is not changed after it is made: numbers, strings, and
  tuples. A functional style makes a new object where it could change
  one.
- ``sorted()`` returns a new list, and ``scan_m`` is the same after it:
  it still starts with 2.5.
- ``.sort()`` changes the list it is called on, and returns ``None``:
  after it, the list itself starts with 12.0.

A Function Is an Object Like Any Other
--------------------------------------

.. code: lecture5/first_class_demo.py 6-17

.. code-block:: python
   :caption: From lecture5/first_class_demo.py

   def to_cm(m: float) -> float:
       return m * 100


   # Without parentheses: the function; with them: a call
   convert = to_cm
   print(convert(2.5), convert is to_cm)
   print(type(to_cm).__name__, type(to_cm(2.5)).__name__)

   # callable(): can this object be called?
   print(callable(to_cm), callable(print), callable(int))
   print(callable(2.5), callable("lidar"), callable(None))

.. output: first_class_demo.txt 1-4

.. code-block:: text

   250.0 True
   function float
   True True True
   False False False

- Functions are **first-class**: a name can refer to one, a list can
  hold one, a call can pass or return one.
- ``convert = to_cm`` has no parentheses, so nothing is called:
  ``convert`` is a second name for the function. ``convert(2.5)`` calls
  it: 250.0, and ``convert is to_cm`` is ``True``. The type of ``to_cm``
  is ``function``, and the type of what it returns is ``float``.
- A **callable** is an object you can call with ``()``: functions,
  built-ins such as ``print``, and types such as ``int``. The first
  test line says that ``to_cm``, ``print``, and ``int`` are all callable:
  a function, a built-in, and a type. The second says that 2.5, a string,
  and ``None`` are not.

A Function Can Take a Function as an Argument
---------------------------------------------

.. code: lecture5/first_class_demo.py 20-26

.. code-block:: python

   # A function that takes a function: a higher-order function
   def apply_to_scan(scan: list[float], func) -> list:
       return [func(r) for r in scan]


   print(apply_to_scan([2.5, 0.9], to_cm))
   print(apply_to_scan([2.5, 0.9], round))

.. output: first_class_demo.txt 5-6

.. code-block:: text

   [250.0, 90.0]
   [2, 1]

- A **higher-order function** takes a function as an argument, or
  returns one.
- ``apply_to_scan()`` does not know what ``func`` does. It calls it once
  per reading: 2.5 × 100 = 250.0 and 0.9 × 100 = 90.0.
- The second call passes the built-in ``round``: 2.5 rounds to 2 (to
  the even neighbor), and 0.9 to 1.
- Pass ``to_cm``, not ``to_cm()``: the parentheses would call it with no
  argument.

key= Calls a Function on Each Item Before Comparing
---------------------------------------------------

.. code: lecture5/first_class_demo.py 3-4,28-39

.. code-block:: python

   import math

   # key=: sorted(), min(), and max() call a function on each item
   waypoints = [(3.0, 0.5), (0.5, 0.0), (1.0, 2.0)]  # (x, y), chosen


   def distance(p: tuple[float, float]) -> float:
       return math.hypot(p[0], p[1])  # From (0, 0)


   print(sorted(waypoints, key=distance))
   print(max(waypoints, key=distance))
   maxima = {"robot_1": 2.1, "robot_2": 1.5, "robot_3": 1.0}
   print(max(maxima, key=maxima.get))  # Lecture 3, Exercise 4

.. output: first_class_demo.txt 7-9

.. code-block:: text

   [(0.5, 0.0), (1.0, 2.0), (3.0, 0.5)]
   (3.0, 0.5)
   robot_1

- ``sorted()``, ``min()``, and ``max()`` compare ``key(item)`` instead
  of the item.
- ``math.hypot(x, y)`` is the square root of x² + y². The distances:
  3.04, 0.50, and 2.24 m, so the order is ``(0.5, 0.0)``,
  ``(1.0, 2.0)``, ``(3.0, 0.5)``.
- ``maxima.get`` is the dictionary's own method: ``max()`` compares the
  values and returns the key. Lecture 3's Exercise 4, task 6, in one
  call.

map() and filter() Take a Function and an Iterable
--------------------------------------------------

.. code: lecture5/first_class_demo.py 42-50

.. code-block:: python

   # map() and filter() take a function and an iterable
   def is_valid(r: float) -> bool:
       return 0.12 <= r <= 12.0  # The lidar of Lecture 2


   scan = [2.5, 0.0, 3.1, 14.0, 1.2]
   print(list(filter(is_valid, scan)))
   print(list(map(to_cm, filter(is_valid, scan))))
   print([to_cm(r) for r in scan if is_valid(r)])

.. output: first_class_demo.txt 10-12

.. code-block:: text

   [2.5, 3.1, 1.2]
   [250.0, 310.0, 120.0]
   [250.0, 310.0, 120.0]

- ``filter(f, items)`` keeps the items for which ``f(item)`` is true;
  ``map(f, items)`` gives ``f(item)`` for each item.
- Both return iterators (Lecture 3), so ``list()`` collects the
  results.
- The comprehension gives the same list and reads in one direction.
  Prefer it when the function is short.

A Dictionary of Functions Picks the Code to Run
-----------------------------------------------

.. code: lecture5/first_class_demo.py 53-64

.. code-block:: python

   # A dictionary of functions: a dispatch table
   def forward(value: float) -> str:
       return f"drive at {value} m/s"


   def turn(value: float) -> str:
       return f"turn by {value} deg"


   handlers = {"forward": forward, "turn": turn}
   for word, value in [("forward", 0.2), ("turn", 90), ("turn", -45)]:
       print(handlers[word](value))

.. output: first_class_demo.txt 13-15

.. code-block:: text

   drive at 0.2 m/s
   turn by 90 deg
   turn by -45 deg

- ``handlers[word]`` looks up a function; ``(value)`` calls it. This is
  a **dispatch table**.
- :doc:`Lecture 2 <../lecture2/l2_lecture>`'s ``match`` picked a branch
  for each command. Here a new command is one more dictionary entry.

A Function Can Return a Function
--------------------------------

.. code: lecture5/first_class_demo.py 67-78

.. code-block:: python

   # A function that returns a function
   def make_range_check(min_m: float, max_m: float):
       def check(r: float) -> bool:
           return min_m <= r <= max_m

       return check


   lidar_ok = make_range_check(0.12, 12.0)  # The lidar of Lecture 2
   sonar_ok = make_range_check(0.02, 4.0)  # 4.0: the sonar of Lecture 2
   print(lidar_ok(5.0), sonar_ok(5.0))
   print(lidar_ok.__name__, lidar_ok is sonar_ok)

.. output: first_class_demo.txt 16-17

.. code-block:: text

   True False
   check False

- Each call of ``make_range_check()`` defines a new ``check`` and
  returns it. ``lidar_ok`` and ``sonar_ok`` are two function objects.
- 5.0 m is inside 0.12 to 12.0, but outside 0.02 to 4.0. The 0.02 is
  chosen for this example.
- ``check`` still reads ``min_m`` and ``max_m`` after
  ``make_range_check()`` has returned: a closure, in the next section.

Your Turn: Three Orders
-----------------------

Three robot names, sorted three ways: plain, by length, and by the number
after the underscore. Think about how Python compares strings.

.. code: lecture5/inclass/key_pred.py all

.. code-block:: python
   :caption: lecture5/inclass/key_pred.py

   names = ["rosbot_2", "rosbot_10", "rosbot_1"]


   def number(name):
       return int(name.split("_")[1])


   print(sorted(names))
   print(sorted(names, key=len))
   print(sorted(names, key=number))

What do the three lines print?

.. dropdown:: Answer
    :class-container: sd-border-success

    .. output: inclass/key_pred.txt all

    .. code-block:: text

       ['rosbot_1', 'rosbot_10', 'rosbot_2']
       ['rosbot_2', 'rosbot_1', 'rosbot_10']
       ['rosbot_1', 'rosbot_2', 'rosbot_10']

    1. ``sorted(names)`` compares the strings: ``"rosbot_1"``,
       ``"rosbot_10"``, ``"rosbot_2"``, because ``"1"`` comes before ``"2"``.
    2. ``key=len`` sees the lengths 8, 9, and 8, and a sort keeps the order
       of equal keys: ``rosbot_2``, ``rosbot_1``, ``rosbot_10``.
    3. ``key=number`` compares the integers 1, 2, and 10.


Lambda Functions and Closures
====================================================

You can pass, store, and return functions. A lambda writes a short one
in place. A closure keeps the names of the call that made it, as
``nonlocal`` did in :doc:`Lecture 4 <../lecture4/l4_lecture>`.

A Lambda Is a Function Written as One Expression
------------------------------------------------

.. code: lecture5/lambda_demo.py 3-11

.. code-block:: python
   :caption: From lecture5/lambda_demo.py

   waypoints = [(3.0, 0.5), (0.5, 0.0), (1.0, 2.0)]  # (x, y), chosen


   def by_y(p):
       return p[1]


   print(sorted(waypoints, key=by_y))
   print(sorted(waypoints, key=lambda p: p[1]))

.. output: lambda_demo.txt 1-2

.. code-block:: text

   [(0.5, 0.0), (3.0, 0.5), (1.0, 2.0)]
   [(0.5, 0.0), (3.0, 0.5), (1.0, 2.0)]

- ``lambda parameters: expression`` makes a function that returns the
  expression. The two sorts give the same list.
- The glossary: "An anonymous inline function consisting of a single
  expression which is evaluated when the function is called".
- Sorted by ``y``: 0.0, then 0.5, then 2.0. (Sorted by distance, in
  `key= Calls a Function on Each Item Before Comparing`_,
  ``(1.0, 2.0)`` came second.)

A Lambda Is a Function Object; to Name It, Use def
--------------------------------------------------

.. code: lecture5/lambda_demo.py 24-27

.. code-block:: python

   # A lambda is a function object; its name is <lambda>
   rules = [lambda r: r < 0.5, lambda r: "low" if r < 0.5 else "ok"]
   print(type(rules[0]).__name__, rules[0].__name__)
   print([rule(0.3) for rule in rules])

.. output: lambda_demo.txt 6-7

.. code-block:: text

   function <lambda>
   [True, 'low']

- Every lambda's name is ``<lambda>``. A conditional expression (Lecture
  2) is allowed: it is one expression.
- PEP 8: "Always use a def statement instead of an assignment statement
  that binds a lambda expression directly to an identifier".

.. code-block:: bash

   uv run ruff check --extend-select E731 lecture5/errors/lambda_assign.py

.. output: ruff_lambda_assign.txt all

.. code-block:: text

   E731 Do not assign a `lambda` expression, use a `def`
    --> lecture5/errors/lambda_assign.py:1:1
     |
   1 | to_cm = lambda m: m * 100
     | ^^^^^^^^^^^^^^^^^^^^^^^^^
   2 | print(to_cm(2.5))
     |
   help: Rewrite `to_cm` as a `def`
     |
     - to_cm = lambda m: m * 100
   1 + def to_cm(m):
   2 +     return m * 100
   3 | print(to_cm(2.5))
     |
   note: This is an unsafe fix and may change runtime behavior

   Found 1 error.
   1 unsafe fix available with `--fix --unsafe-fixes`.

A Closure Keeps the Names of Its Enclosing Call
-----------------------------------------------

.. code: lecture5/closures_demo.py 4-18

.. code-block:: python
   :caption: From lecture5/closures_demo.py

   def make_counter():
       count = 0

       def increment():
           nonlocal count
           count += 1
           return count

       return increment


   scans = make_counter()
   print(scans(), scans(), scans())
   images = make_counter()
   print(images(), scans())

.. output: closures_demo.txt 1-2

.. code-block:: text

   1 2 3
   1 4

- A **closure** is a nested function that uses a name of its
  enclosing function, and keeps it after that function has returned.
- ``scans`` counts 1, 2, 3. ``images`` starts at 1: each call of
  ``make_counter()`` made its own ``count``. Then ``scans`` gives 4.

Where Each Counter Keeps Its count
----------------------------------

.. figure:: /_static/images/l5/closure_cell.svg
   :alt: Two rows. Tag 1: the name scans has an arrow to a function object increment; its __closure__ has an arrow to a cell for count, which has an arrow to the int 4. Tag 2: the name images has an arrow to another function object increment, whose cell for count has an arrow to the int 1.
   :width: 90%

   After ``print(images(), scans())`` printed ``1 4``. 1: ``scans`` and
   its cell. 2: ``images`` and its own cell.

.. code: lecture5/closures_demo.py 19-20

.. code-block:: python
   :caption: From lecture5/closures_demo.py

   print(scans.__code__.co_freevars)
   print(scans.__closure__[0].cell_contents)

.. output: closures_demo.txt 3-4

.. code-block:: text

   ('count',)
   4

- ``co_freevars`` lists the names the function keeps; ``__closure__``
  holds where it keeps them. ``scans`` has one cell, for ``count``, and
  the cell holds 4. ``images`` has its own cell, which holds 1.
- Both calls of ``make_counter()`` have returned, and their frames are
  gone. Each cell lives on because a function refers to it.
- ``nonlocal count`` makes ``count += 1`` write to the cell, not to a
  new local name.

A Function Made in a Loop Reads the Loop Variable When Called
-------------------------------------------------------------

.. code: lecture5/errors/late_binding.py all

.. code-block:: python
   :caption: lecture5/errors/late_binding.py

   checks = []
   for limit in [0.5, 1.0, 2.0]:
       checks.append(lambda r: r < limit)
   print(limit, [check(0.8) for check in checks])

.. output: err_late_binding.txt all

.. code-block:: text

   2.0 [True, True, True]

- The intent: three checks, ``r < 0.5``, ``r < 1.0``, and ``r < 2.0``,
  so 0.8 should give ``False, True, True``.
- Each lambda reads ``limit`` when it is called, after the loop, when
  ``limit`` is 2.0.
- The FAQ: the loop variable "is accessed when the lambda is called",
  not when the lambda is made.

.. code-block:: bash

   uv run ruff check lecture5/errors/late_binding.py

.. output: ruff_late_binding.txt all

.. code-block:: text

   B023 Function definition does not bind loop variable `limit`
    --> lecture5/errors/late_binding.py:3:33
     |
   1 | checks = []
   2 | for limit in [0.5, 1.0, 2.0]:
   3 |     checks.append(lambda r: r < limit)
     |                                 ^^^^^
   4 | print(limit, [check(0.8) for check in checks])
     |

   Found 1 error.

A Default Value Keeps Each Loop Value
-------------------------------------

.. code: lecture5/closures_demo.py 35-39

.. code-block:: python
   :caption: The fix, in lecture5/closures_demo.py

   # A default value is evaluated when the lambda is made
   checks = []
   for limit in [0.5, 1.0, 2.0]:
       checks.append(lambda r, limit=limit: r < limit)
   print([check(0.8) for check in checks])

.. output: closures_demo.txt 7

.. code-block:: text

   [False, True, True]

- A default value is evaluated when the function is made
  (:doc:`Lecture 4 <../lecture4/l4_lecture>`, "A Default Value Is Created
  Once, When def Runs"). Each lambda gets the value ``limit`` has at that
  moment: 0.5, 1.0, then 2.0.
- 0.8 < 0.5 is ``False``; 0.8 < 1.0 and 0.8 < 2.0 are ``True``.

.. tip::

   When you make callbacks in a loop, one per topic or one per robot,
   bind the loop value when you make each one.

Your Turn: The Value of k
-------------------------

``make_multiplier()`` returns a lambda that uses ``k``. The program makes a
doubler and a tripler. Then the module defines its own ``k``, equal to 10.

.. code: lecture5/inclass/closure_pred.py all

.. code-block:: python
   :caption: lecture5/inclass/closure_pred.py

   def make_multiplier(k):
       return lambda x: x * k


   double = make_multiplier(2)
   triple = make_multiplier(3)
   print(double(5), triple(5))
   k = 10
   print(double(5))

What do the two ``print`` calls show?

.. dropdown:: Answer
    :class-container: sd-border-success

    .. output: inclass/closure_pred.txt all

    .. code-block:: text

       10 15
       10

    1. Each call of ``make_multiplier()`` keeps its own ``k``: 2 and 3. So
       ``double(5)`` is 10 and ``triple(5)`` is 15.
    2. The module's ``k = 10`` is a different name, in a different scope.
       The lambda finds ``k`` in its enclosing call first and never looks
       there, so ``double(5)`` is still 10.
    3. This is a closure, as before, written with a lambda.

Exercise 1, "Recursion, Lambdas, and Closures (In Class)", on the
:doc:`exercises page <l5_exercises>` practices recursion, lambdas, and
closures. It takes about 10 minutes in class.


Decorators
====================================================

A closure keeps the names of the call that made it. A decorator returns
a wrapper around your function, and the wrapper is a closure.

A Decorator Takes a Function and Returns a New One
--------------------------------------------------

.. code: lecture5/decorator_demo.py 4-13

.. code-block:: python
   :caption: From lecture5/decorator_demo.py

   def log_calls(func):
       print(f"Decorating {func.__name__}")  # Runs once, when applied

       def wrapper(distance_m, speed_mps):
           print(f"Calling {func.__name__}{(distance_m, speed_mps)}")
           result = func(distance_m, speed_mps)
           print(f"{func.__name__} returned {result}")
           return result

       return wrapper

- The glossary: a decorator is "A function returning another function,
  usually applied as a function transformation using the ``@wrapper``
  syntax".
- ``log_calls()`` defines a new function, ``wrapper``, and returns it.
  ``wrapper`` prints, calls the original function ``func``, prints its
  result, and returns it. ``log_calls()`` returns the wrapper itself,
  not a call of it.
- The first ``print``, the one in ``log_calls()`` outside ``wrapper``,
  runs once, when ``log_calls()`` is applied. It does not run again at
  each call.
- ``wrapper`` uses ``func``, a name of the enclosing call: it is a
  closure, as in the last section, so it keeps ``func`` after
  ``log_calls()`` returns. That is why the wrapper can still call the
  original function later.

Decorating by Hand: Rebinding the Function's Name
-------------------------------------------------

.. code: lecture5/decorator_demo.py 16-22

.. code-block:: python
   :caption: From lecture5/decorator_demo.py, after log_calls

   def drive_time(distance_m, speed_mps):
       """Seconds to drive distance_m at speed_mps (Lecture 4)."""
       return distance_m / speed_mps


   drive_time = log_calls(drive_time)  # The name now refers to wrapper
   print(drive_time(12.0, 1.5))  # Values chosen for this example

.. output: decorator_demo.txt all

.. code-block:: text

   Decorating drive_time
   Calling drive_time(12.0, 1.5)
   drive_time returned 8.0
   8.0

``drive_time()`` is :doc:`Lecture 4 <../lecture4/l4_lecture>`'s
function: seconds to drive a distance at a speed. The last two lines do
three things, in this order:

1. ``log_calls(drive_time)`` runs once: it prints ``Decorating
   drive_time`` and returns ``wrapper``.
2. The assignment binds the name ``drive_time`` to ``wrapper``.
3. ``drive_time(12.0, 1.5)`` calls ``wrapper``, which prints ``Calling
   drive_time(12.0, 1.5)``, calls the original function, and prints
   ``drive_time returned 8.0``. The last line is the call's own print:
   12.0 m at 1.5 m/s is 8.0 s. The values are chosen for this example.

The Names After drive_time = log_calls(drive_time)
--------------------------------------------------

.. figure:: /_static/images/l5/decorator_rebind.svg
   :alt: Tag 1: a gray box, the module's namespace, holds the name drive_time. It has an arrow to a red box, a function object named wrapper. Tag 2: the wrapper's __closure__ has an arrow down to a cell object for the name func. The cell has an arrow to tag 3: a function object named drive_time, the function that def drive_time made.
   :width: 70%

   The names after ``drive_time = log_calls(drive_time)``. 1: the
   module's name ``drive_time``. 2: the ``wrapper`` function, and its
   closure cell for ``func``. 3: the function that ``def drive_time``
   made.

Before the assignment, ``drive_time`` referred to 3. Now it refers to 2,
and only the cell of 2 still refers to 3. A caller writes
``drive_time(...)`` as before and gets the logging, with no change to the
code of 3.

The @ Line Decorates the Function When def Runs
-----------------------------------------------

.. code: lecture5/at_syntax_demo.py 16-24

.. code-block:: python
   :caption: From lecture5/at_syntax_demo.py (log_calls as in decorator_demo.py)

   @log_calls  # The same as drive_time = log_calls(drive_time)
   def drive_time(distance_m, speed_mps):
       """Seconds to drive distance_m at speed_mps (Lecture 4)."""
       return distance_m / speed_mps


   print("Before the first call")
   print(drive_time(9.0, 1.5))  # Values chosen for this example
   print(drive_time.__name__, drive_time.__doc__)

.. output: at_syntax_demo.txt all

.. code-block:: text

   Decorating drive_time
   Before the first call
   Calling drive_time(9.0, 1.5)
   drive_time returned 6.0
   6.0
   wrapper None

- Writing the assignment after every ``def`` would be tedious, so Python
  has the ``@`` line. The glossary: "The decorator syntax is merely
  syntactic sugar".
- The ``@`` line runs ``drive_time = log_calls(drive_time)`` right after
  the ``def``: once, before any call. ``Decorating drive_time`` prints
  before ``Before the first call``, because the decoration happened when
  the ``def`` ran.
- The call prints its two logging lines and the result, 6.0: 9.0 m at
  1.5 m/s.
- ``wrapper None``: the name refers to ``wrapper``, which has no
  docstring. We lost the name and the docstring of the original
  function. `*args, **kwargs, and functools.wraps`_ fixes that.

A Wrapper with Fixed Parameters Fits One Kind of Function
---------------------------------------------------------

.. code: lecture5/errors/wrapper_two_args.py all

.. code-block:: python
   :caption: lecture5/errors/wrapper_two_args.py

   def log_calls(func):
       def wrapper(distance_m, speed_mps):  # Fits drive_time() only
           print(f"Calling {func.__name__}")
           return func(distance_m, speed_mps)

       return wrapper


   @log_calls
   def recharge_time(battery):
       """Minutes to fill the battery at 5% per minute."""
       return (100 - battery) / 5


   print(recharge_time(40))

.. output: err_wrapper_two_args.txt all short

.. code-block:: text

   Traceback (most recent call last):
     File ".../wrapper_two_args.py", line 15, in <module>
       print(recharge_time(40))
             ^^^^^^^^^^^^^^^^^
   TypeError: log_calls.<locals>.wrapper() missing 1 required positional argument: 'speed_mps'

This ``wrapper`` takes exactly two parameters, ``distance_m`` and
``speed_mps``. It fits ``drive_time()``. Here it decorates
``recharge_time()``, which takes one: the battery level.

- ``recharge_time(40)`` calls ``wrapper(40)``, and ``wrapper`` needs two
  arguments. The traceback's last line is a ``TypeError``.
- The error names ``wrapper``, not ``recharge_time``: after decorating,
  the name refers to the wrapper. A wrapper with fixed parameters fits
  one kind of function. The wrapper in `*args, **kwargs, and
  functools.wraps`_ fits any function.

\*args, \*\*kwargs, and functools.wraps
---------------------------------------

.. code: lecture5/wraps_demo.py 3-12

.. code-block:: python
   :caption: From lecture5/wraps_demo.py

   import functools


   def log_calls(func):
       @functools.wraps(func)  # Copies __name__, __doc__, ... from func
       def wrapper(*args, **kwargs):
           print(f"Calling {func.__name__} with {args} {kwargs}")
           return func(*args, **kwargs)

       return wrapper

- ``*args`` collects the positional arguments in a tuple and
  ``**kwargs`` the keyword arguments in a dictionary
  (:doc:`Lecture 4 <../lecture4/l4_lecture>`). ``func(*args, **kwargs)``
  passes them all on, so one wrapper fits any function.
- ``@functools.wraps(func)`` is itself a decorator. It copies the name,
  the docstring, and other attributes of ``func`` to ``wrapper``.
- The library, for ``update_wrapper()``, which ``wraps`` calls: "If the
  wrapper function is not updated, the metadata of the returned
  function will reflect the wrapper definition rather than the
  original function definition".

One Decorator on Two Different Functions
----------------------------------------

.. code: lecture5/wraps_demo.py 15-29

.. code-block:: python
   :caption: From lecture5/wraps_demo.py, after log_calls

   @log_calls
   def drive_time(distance_m, speed_mps):
       """Seconds to drive distance_m at speed_mps (Lecture 4)."""
       return distance_m / speed_mps


   @log_calls
   def recharge_time(battery, pct_per_min=5):
       """Minutes to fill the battery; 5% per minute is an example rate."""
       return (100 - battery) / pct_per_min


   print(drive_time(12.0, speed_mps=1.5))
   print(recharge_time(40))
   print(drive_time.__name__, "|", drive_time.__doc__)

.. output: wraps_demo.txt all

.. code-block:: text

   Calling drive_time with (12.0,) {'speed_mps': 1.5}
   8.0
   Calling recharge_time with (40,) {}
   12.0
   drive_time | Seconds to drive distance_m at speed_mps (Lecture 4).

- One wrapper passes two arguments to ``drive_time()``, one of them by
  keyword, and one to ``recharge_time()``. The wrapper prints them as a
  tuple and a dictionary. (100 - 40) / 5 = 12.0 min, at the example
  rate of 5% per minute.
- The last line: the original name and docstring, copied by
  ``functools.wraps``.

A Decorator That Takes an Argument: repeat(times)
-------------------------------------------------

.. code: lecture5/repeat_demo.py 6-19

.. code-block:: python
   :caption: From lecture5/repeat_demo.py

   def repeat(times):
       """Make a decorator that calls the function times times."""

       def decorator(func):
           @functools.wraps(func)
           def wrapper(*args, **kwargs):
               results = []
               for _ in range(times):
                   results.append(func(*args, **kwargs))
               return results

           return wrapper

       return decorator

What if the decorator needs a setting, such as how many times to call
the function? Then you need one more level.

- ``repeat(times)`` is not a decorator: it makes one. ``decorator`` and
  ``wrapper`` are closures that keep ``times``.
- ``wrapper`` makes an empty list, calls the function ``times`` times,
  appends each result, and returns the list. The loop variable is ``_``
  because the loop never uses it.

Reading a Range Sensor Three Times per Call
-------------------------------------------

.. code: lecture5/repeat_demo.py 22-33

.. code-block:: python
   :caption: From lecture5/repeat_demo.py, after repeat

   readings = iter([2.52, 2.47, 2.55, 2.50, 2.49, 2.53])  # chosen


   @repeat(times=3)
   def read_range():
       """One range reading in meters."""
       return next(readings)


   print(read_range())
   print(read_range())
   print(read_range.__name__, read_range.__doc__)

.. output: repeat_demo.txt all

.. code-block:: text

   [2.52, 2.47, 2.55]
   [2.5, 2.49, 2.53]
   read_range One range reading in meters.

A range sensor does not give the same reading each time. ``readings``
is an iterator of six readings, chosen for this example, and
``read_range()`` returns the next one.

What ``@repeat(times=3)`` does:

1. ``repeat(times=3)`` runs first and returns ``decorator``.
2. ``decorator(read_range)`` returns ``wrapper``, and the name
   ``read_range`` is bound to it.
3. ``read_range()`` calls ``wrapper``: three readings, returned in a
   list.

The first call prints a list of three readings: 2.52, 2.47, and 2.55.
The second call uses the next three: 2.5, 2.49, and 2.53. The last line
prints ``read_range`` and its docstring, because ``functools.wraps``
copied them.

Your Turn: The Missing Line of a Wrapper
----------------------------------------

This decorator has the same three levels as ``repeat(times)``, and the
same loop. But its wrapper does not return a list. It returns the mean
of the readings it takes. The wrapper adds each reading to ``total``,
and one line is missing.

.. code-block:: python
   :caption: lecture5/inclass/repeat_fill.py, with the last line of the wrapper left out

   def average(times):
       def decorator(func):
           @functools.wraps(func)
           def wrapper(*args, **kwargs):
               total = 0
               for _ in range(times):
                   total += func(*args, **kwargs)
               # your line

           return wrapper

       return decorator

The wrapper of ``@average(times=3)`` must return the mean of the
readings it takes. Which line replaces the comment?

.. dropdown:: Answer
    :class-container: sd-border-success

    .. code: lecture5/inclass/repeat_fill.py 4-15

    .. code-block:: python
       :caption: lecture5/inclass/repeat_fill.py

       def average(times):
           def decorator(func):
               @functools.wraps(func)
               def wrapper(*args, **kwargs):
                   total = 0
                   for _ in range(times):
                       total += func(*args, **kwargs)
                   return total / times

               return wrapper

           return decorator

    .. output: inclass/repeat_fill.txt all

    .. code-block:: text

       2.5
       2.4

    - ``return total / times``: after the loop, ``total`` is the sum of
      the readings, and dividing by ``times`` gives their mean.
    - ``return total`` would give the sum, 7.5, not the mean.
    - The two calls take 2.4, 2.5, 2.6 and then 2.2, 2.4, 2.6: the means
      are 2.5 and 2.4.
    - ``total`` starts as the int 0, and adding floats makes it a float.

Decorators in This Course
-------------------------

.. list-table::
   :header-rows: 1
   :widths: 34 44 22
   :class: compact-table

   * - Decorator
     - What it makes
     - Taught in
   * - ``@property``, ``@name.setter``
     - A property: a method run on reading or assigning
     - Lecture 7
   * - ``@functools.wraps(func)``
     - A wrapper with the name and docstring of ``func``
     - This section
   * - ``@classmethod``, ``@staticmethod``
     - A method that receives the class, or nothing
     - Lecture 8
   * - ``@dataclass``
     - A class with ``__init__``, ``__repr__``, and ``__eq__`` written
       for it
     - Lecture 8
   * - ``@abstractmethod``
     - A method that every subclass you make objects of must define
     - Lecture 8
   * - ``@runtime_checkable``
     - A protocol that ``isinstance()`` can check
     - Lecture 8

Two ``@`` lines: the one closest to ``def`` applies first. ``@a`` above
``@b`` above ``def f`` is ``f = a(b(f))``.

Your Turn: Two Decorators
-------------------------

``tag(label)`` makes a decorator, and two of them decorate ``reading()``.
The wrapper is a lambda, as in the lambda section.

.. code: lecture5/inclass/stack_pred.py all

.. code-block:: python
   :caption: lecture5/inclass/stack_pred.py

   def tag(label):
       def decorator(func):
           return lambda x: f"{label}({func(x)})"

       return decorator


   @tag("a")
   @tag("b")
   def reading(x):
       return x


   print(reading(2.5))

What does it print? Which label comes first?

.. dropdown:: Answer
    :class-container: sd-border-success

    .. output: inclass/stack_pred.txt all

    .. code-block:: text

       a(b(2.5))

    - ``tag("b")`` wraps ``reading`` first, then ``tag("a")`` wraps that
      result.
    - The call gives ``a(b(2.5))``: the label of the outer wrapper comes
      first. The other answers swap the order, or forget that each wrapper
      adds parentheses.

Exercise 2, "Two Decorators for a Range Reading (In Class)", on the
:doc:`exercises page <l5_exercises>` practices decorators. It takes
about 10 minutes in class.


Callbacks and Partial Functions
====================================================

A decorator received your function and called it for you. A callback
goes further: you give a function to other code, and that code calls it
later. ROS 2 is built this way: a subscriber takes a callback, and so
does a timer.

A Callback Is a Function That Other Code Calls Later
----------------------------------------------------

.. code: lecture5/callbacks_demo.py 3-19

.. code-block:: python
   :caption: From lecture5/callbacks_demo.py

   from collections.abc import Callable
   from functools import partial

   subscribers: dict[str, list[Callable]] = {}  # Topic -> callbacks


   def subscribe(topic: str, callback: Callable) -> None:
       """Call callback(msg) for each message published on topic."""
       if topic not in subscribers:
           subscribers[topic] = []
       subscribers[topic].append(callback)


   def publish(topic: str, msg) -> None:
       """Call every callback subscribed to topic, in order."""
       for callback in subscribers.get(topic, []):
           callback(msg)

- The glossary: a **callback** is "A subroutine function which is
  passed as an argument to be executed at some point in the future".
- ``subscribe()`` stores a function in a list, per topic. ``publish()``
  calls every stored function with the message.
- ``Callable`` (from ``collections.abc``) is the type hint for
  something you can call.

Publishing a Message Calls Each Subscriber's Callback
-----------------------------------------------------

.. code: lecture5/callbacks_demo.py 22-35

.. code-block:: python

   def on_scan(ranges_m: list[float]) -> None:
       print(f"on_scan: nearest {min(ranges_m)} m")


   def on_battery(pct: int) -> None:
       print(f"on_battery: {pct}%")


   subscribe("/scan", on_scan)
   subscribe("/battery", on_battery)
   publish("/scan", [2.5, 0.9, 3.1])
   publish("/battery", 87)  # 87%: chosen for this example
   publish("/scan", [0.4, 1.2])
   publish("/odom", (1.0, 2.0))  # No subscriber: nothing happens

.. output: callbacks_demo.txt 1-3

.. code-block:: text

   on_scan: nearest 0.9 m
   on_battery: 87%
   on_scan: nearest 0.4 m

- Your code never calls ``on_scan()``. ``publish()`` does, once per
  message on ``/scan``.
- ``/odom`` has no subscriber, so its message reaches no callback.

A Timer Calls Its Callback Once per Period
------------------------------------------

.. code: lecture5/callbacks_demo.py 38-48

.. code-block:: python

   # A timer calls its callback once per period (simulated time)
   def run_timer(period_s: float, callback: Callable, ticks: int) -> None:
       for k in range(1, ticks + 1):
           callback(k * period_s)


   def on_tick(t: float) -> None:
       print(f"tick at t = {t:.1f} s")


   run_timer(0.5, on_tick, 3)  # 0.5 s and 3 ticks: chosen

.. output: callbacks_demo.txt 4-6

.. code-block:: text

   tick at t = 0.5 s
   tick at t = 1.0 s
   tick at t = 1.5 s

- The time is simulated: ``k * period_s`` for ``k`` = 1, 2, 3 gives 0.5,
  1.0, and 1.5 s, without waiting.
- rclpy's ``create_timer()`` takes a period and a callback. Its
  docstring: "If autostart is ``True`` (the default), the timer will be
  started and every ``timer_period_sec`` number of seconds the provided
  callback function will be called".

Reading a Real Signature: rclpy's create_subscription()
-------------------------------------------------------

.. output: rclpy_create_subscription.txt all

.. code-block:: python
   :caption: From rclpy/node.py in ROS 2 Jazzy

   def create_subscription(
       self,
       msg_type,
       topic: str,
       callback: Callable[[MsgType], None],
       qos_profile: Union[QoSProfile, int],
       *,
       callback_group: Optional[CallbackGroup] = None,
       event_callbacks: Optional[SubscriptionEventCallbacks] = None,
       qos_overriding_options: Optional[QoSOverridingOptions] = None,
       raw: bool = False,
       content_filter_options: Optional[ContentFilterOptions] = None
   ) -> Subscription:

- ``callback: Callable[[MsgType], None]``: a callable that takes one
  message and returns nothing, like ``on_scan()``.
- The bare ``*``: the five parameters after it are keyword-only, each
  with a default.
- ``Optional[X]`` is the older spelling of ``X | None``. ``self``:
  Lecture 7. In Lecture 9 we call this method.

functools.partial Fills In Some Arguments Now
---------------------------------------------

.. code: lecture5/partial_demo.py 3-13

.. code-block:: python
   :caption: From lecture5/partial_demo.py

   from functools import partial


   def in_range(r: float, min_m: float, max_m: float) -> bool:
       return min_m <= r <= max_m


   lidar_ok = partial(in_range, min_m=0.12, max_m=12.0)
   print(lidar_ok(5.0), lidar_ok(14.0))
   print(type(lidar_ok).__name__)
   print(lidar_ok.func.__name__, lidar_ok.args, lidar_ok.keywords)

.. output: partial_demo.txt 1-3

.. code-block:: text

   True False
   partial
   in_range () {'min_m': 0.12, 'max_m': 12.0}

- ``partial(f, ...)`` returns a new callable. Calling it calls ``f``
  with the stored arguments plus the new ones.
- ``.func``, ``.args``, and ``.keywords`` show what it stores.

A Callback That Needs More Than the Message
-------------------------------------------

.. code: lecture5/callbacks_demo.py 51-58

.. code-block:: python

   # A callback that needs more than the message
   def log_scan(robot: str, ranges_m: list[float]) -> None:
       print(f"{robot}: {len(ranges_m)} readings")


   subscribe("/scan", partial(log_scan, "rosbot_01"))
   subscribe("/scan", lambda msg: log_scan("rosbot_02", msg))
   publish("/scan", [1.5, 2.0])

.. output: callbacks_demo.txt 7-9

.. code-block:: text

   on_scan: nearest 1.5 m
   rosbot_01: 2 readings
   rosbot_02: 2 readings

- ``publish()`` passes one argument, the message. ``log_scan()`` also
  needs the robot's name.
- ``partial(log_scan, "rosbot_01")`` fills in the name now; ``publish()``
  adds the message later. The lambda does the same.
- ``/scan`` now has three callbacks, called in the order they
  subscribed: ``on_scan``, then the partial, then the lambda.

Three Ways to Fill In an Argument
---------------------------------

.. code: lecture5/partial_demo.py 24-38

.. code-block:: python

   # A closure that fills in speed_mps
   def make_driver(speed_mps):
       def drive(distance_m):
           return drive_time(distance_m, speed_mps)

       return drive


   # Three ways to fill in an argument
   fillers = [
       partial(drive_time, speed_mps=0.25),
       lambda d: drive_time(d, 0.25),
       make_driver(0.25),
   ]
   print([f(3.0) for f in fillers])

.. output: partial_demo.txt 5

.. code-block:: text

   [12.0, 12.0, 12.0]

.. list-table::
   :header-rows: 1
   :widths: 16 42 42
   :class: compact-table

   * - Way
     - Good for
     - Note
   * - ``partial``
     - Fixing arguments of an existing function
     - Shows them in ``.args`` and ``.keywords``
   * - ``lambda``
     - A short expression, used once
     - One expression only
   * - Closure
     - Logic or state of your own
     - A full ``def``; can have a docstring

Your Turn: Three Callbacks
--------------------------

A list holds three callables: the built-in ``print``, a ``partial`` of
``print`` with the text ``scan:``, and a function ``shout()``. A loop calls
each one with the message ``ok``.

.. code: lecture5/inclass/callback_pred.py all

.. code-block:: python
   :caption: lecture5/inclass/callback_pred.py

   from functools import partial


   def shout(msg):
       print(msg.upper())


   tagged = partial(print, "scan:")
   callbacks = [print, tagged, shout]
   for callback in callbacks:
       callback("ok")

What does the loop print? Write the three lines.

.. dropdown:: Answer
    :class-container: sd-border-success

    .. output: inclass/callback_pred.txt all

    .. code-block:: text

       ok
       scan: ok
       OK

    1. ``print`` alone prints ``ok``.
    2. ``partial(print, "scan:")`` puts ``scan:`` first: ``scan: ok``.
    3. ``shout`` prints the upper-case text: ``OK``.
    4. The callbacks run in the order of the list. The partial has ``scan:``
       already filled in, and the loop adds the message after it.

Your Turn: A Partial with Keyword Arguments
-------------------------------------------

A partial can store keyword arguments too. ``slow`` stores the speed 0.25
and the wait 2.0 s of ``drive_time()``. The values are chosen for this
example.

.. code: lecture5/inclass/partial_kw_pred.py all

.. code-block:: python
   :caption: lecture5/inclass/partial_kw_pred.py

   from functools import partial


   def drive_time(distance_m, speed_mps, wait_s=0.0):
       return distance_m / speed_mps + wait_s


   slow = partial(drive_time, speed_mps=0.25, wait_s=2.0)
   print(slow(1.0))
   print(slow(1.0, speed_mps=0.5))
   print(slow.keywords)

What do the first two lines print? The second call gives ``speed_mps``
again.

.. dropdown:: Answer
    :class-container: sd-border-success

    .. output: inclass/partial_kw_pred.txt all

    .. code-block:: text

       6.0
       4.0
       {'speed_mps': 0.25, 'wait_s': 2.0}

    1. ``slow(1.0)`` uses both stored keywords: 1.0 / 0.25 + 2.0 is 6.0.
    2. In the second call, ``speed_mps=0.5`` replaces the stored 0.25:
       1.0 / 0.5 + 2.0 is 4.0. A keyword in the call wins over a keyword
       that the partial stored, and there is no error.
    3. ``slow.keywords`` still holds 0.25 and 2.0: the override lasted for
       that call only.

Exercise 3, "Callbacks for Two Robots (In Class)", on the
:doc:`exercises page <l5_exercises>` practices callbacks, a function
that makes a filter, ``functools.partial``, and a closure. It takes
about 15 minutes in class.


Putting It All Together
====================================================

You now have functions as values, lambdas and closures, decorators,
callbacks, and ``partial``. A robot program uses several of them at
once. Here they work together.

Exercise 4, "Putting It All Together (In Class)", on the :doc:`exercises
page <l5_exercises>` is the last exercise in class. It takes about 15
minutes. It builds one pipeline from a decorator, a closure, a
``partial``, and two lambdas.


Next Class
====================================================

:doc:`L6: NumPy and Matplotlib for Robotics </lectures/lecture6/l6_index>`
(Tuesday, March 9):

- NumPy arrays versus Python lists
- Shape, data type, indexing, slicing, and Boolean masks
- Vectorized operations and broadcasting
- Vectors, rotation matrices, and 2D transforms
- A laser scan as an array: the nearest obstacle and invalid readings
- Plotting a trajectory and a scan with Matplotlib
- Reading and writing files: text, JSON, and CSV

Before the next class:

- Run every program in ``lecture5/``, change its values, and predict
  each output before you run it.
- All four exercises of Lecture 5 are done in class. Their solutions
  are on the :doc:`exercises page <l5_exercises>`.
- Assignment 1 is due today, March 2. Assignment 2 is posted on March
  9. AI tools are not permitted for the individual assignments.
- Read the :doc:`Memory reading </reading_material/memory/mem_index>`,
  "Measuring Memory": a list of floats against a NumPy array. Lecture
  6 builds on it.
