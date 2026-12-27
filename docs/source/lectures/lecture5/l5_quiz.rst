====================================================
L5: Self-Check Quiz
====================================================

This self-check quiz covers Lecture 5. It is practice: it is not graded.

.. note::

   **Instructions:**

   - Multiple choice questions have exactly one correct answer.
   - True/False questions ask whether the statement is correct as
     written.
   - Answer first, then open the dropdown.


----


Multiple Choice
===============

.. admonition:: Question 1
   :class: hint

   What does this program print?

   .. code-block:: python

      def shout(func):
          def wrapper():
              return func().upper()

          return wrapper


      @shout
      def status():
          return "active"


      print(status(), status.__name__)

   A. ``active status``
   B. ``ACTIVE wrapper``
   C. ``ACTIVE status``
   D. ``active wrapper``

.. dropdown:: Answer
   :class-container: sd-border-success

   **B**, ``ACTIVE wrapper``

   *Explanation:* ``@shout`` binds ``status`` to ``wrapper``, which returns the original result in upper case. Without ``functools.wraps``, the name is the wrapper's.


.. admonition:: Question 2
   :class: hint

   In what order does this program print?

   .. code-block:: python

      def tag(func):
          print("tagging")
          return func


      @tag
      def f():
          return 1


      print("start")
      print(f())

   A. ``start``, ``tagging``, ``1``
   B. ``start``, ``1``
   C. ``tagging``, ``start``, ``1``
   D. ``start``, ``1``, ``tagging``

.. dropdown:: Answer
   :class-container: sd-border-success

   **C**, ``tagging``, ``start``, ``1``

   *Explanation:* The ``@`` line calls the decorator once, right after the ``def`` runs, before any call of ``f``.


.. admonition:: Question 3
   :class: hint

   Which line does the same as ``@a`` on one line, ``@b`` on the next,
   then ``def f(): ...``?

   A. ``f = b(a(f))``
   B. ``f = a(b(f))``
   C. ``f = a(f) + b(f)``
   D. ``f = a(f)``, and ``b`` is ignored

.. dropdown:: Answer
   :class-container: sd-border-success

   **B**, ``f = a(b(f))``

   *Explanation:* The decorator closest to ``def`` applies first. Run with two decorators that print their names, the order is ``b`` then ``a``.


.. admonition:: Question 4
   :class: hint

   What does this program print?

   .. code-block:: python

      import functools


      def double_result(func):
          @functools.wraps(func)
          def wrapper(*args, **kwargs):
              return 2 * func(*args, **kwargs)

          return wrapper


      @double_result
      def add(x, y=1):
          return x + y


      print(add(2, y=3), add.__name__)

   A. ``10 add``
   B. ``10 wrapper``
   C. ``5 add``
   D. ``TypeError``: the wrapper takes no keyword arguments

.. dropdown:: Answer
   :class-container: sd-border-success

   **A**, ``10 add``

   *Explanation:* ``**kwargs`` collects ``y=3`` and passes it on, so ``add(2, y=3)`` is 5 and the wrapper doubles it to 10. ``functools.wraps`` copies the name ``add`` to the wrapper.


.. admonition:: Question 5
   :class: hint

   In what order does this program print?

   .. code-block:: python

      def scale(factor):
          print("scale called")

          def decorator(func):
              print("decorator called")
              return func

          return decorator


      @scale(2.0)
      def h():
          return 1


      print("start")

   A. ``start``, ``scale called``, ``decorator called``
   B. ``scale called``, ``start``, ``decorator called``
   C. ``scale called``, ``decorator called``, ``start``
   D. ``decorator called``, ``scale called``, ``start``

.. dropdown:: Answer
   :class-container: sd-border-success

   **C**, ``scale called``, ``decorator called``, ``start``

   *Explanation:* ``@scale(2.0)`` first calls ``scale(2.0)``, which returns ``decorator``. Then Python calls ``decorator(h)``. Both happen when the ``def`` runs, before ``print("start")``.


.. admonition:: Question 6
   :class: hint

   What does ``sorted([(1, "b"), (2, "a")], key=lambda p: p[1])`` return?

   A. ``[(1, 'b'), (2, 'a')]``
   B. ``[(2, 'a'), (1, 'b')]``
   C. ``['a', 'b']``
   D. ``[1, 2]``

.. dropdown:: Answer
   :class-container: sd-border-success

   **B**, ``[(2, 'a'), (1, 'b')]``

   *Explanation:* ``sorted()`` compares ``key(item)``, here the second item of each tuple: ``"a"`` comes before ``"b"``. It returns the items themselves, not the keys.


.. admonition:: Question 7
   :class: hint

   With ``from functools import partial`` and ``p = partial(pow, 2)``, what does ``p(5)`` return?

   A. ``25``
   B. ``10``
   C. ``32``
   D. ``7``

.. dropdown:: Answer
   :class-container: sd-border-success

   **C**, ``32``

   *Explanation:* The stored positional argument fills the first parameter, so ``p(5)`` calls ``pow(2, 5)``: 2 to the power 5 is 32.


.. admonition:: Question 8
   :class: hint

   What does this program print?

   .. code-block:: python

      def make_counter():
          count = 0

          def increment():
              nonlocal count
              count += 1
              return count

          return increment


      c1 = make_counter()
      c2 = make_counter()
      print(c1(), c1(), c2())

   A. ``1 2 3``
   B. ``1 1 1``
   C. ``1 2 1``
   D. ``0 1 0``

.. dropdown:: Answer
   :class-container: sd-border-success

   **C**, ``1 2 1``

   *Explanation:* Each call of ``make_counter()`` makes its own ``count``. ``c1`` counts 1, 2. ``c2`` has its own cell and counts 1.


.. admonition:: Question 9
   :class: hint

   What does this program print?

   .. code-block:: python

      log = []


      def on_msg(m):
          log.append(m)


      def publish(callback, msgs):
          for m in msgs:
              callback(m)


      publish(on_msg, [1, 2])
      print(log)

   A. ``[]``
   B. ``[1, 2]``
   C. ``[on_msg]``
   D. ``TypeError``: ``on_msg`` is called with no argument

.. dropdown:: Answer
   :class-container: sd-border-success

   **B**, ``[1, 2]``

   *Explanation:* ``on_msg`` is a callback: the program passes the function, without parentheses, and ``publish()`` calls it once for each message.


True or False
=============

.. admonition:: Question 10
   :class: hint

   After ``fs = []`` and ``for k in range(3): fs.append(lambda: k)``, the calls ``[f() for f in fs]`` give ``[0, 1, 2]``.

.. dropdown:: Answer
   :class-container: sd-border-success

   **False**

   *Explanation:* Each lambda reads ``k`` when it is called, after the loop, when ``k`` is 2: the result is ``[2, 2, 2]``. ``lambda k=k: k`` keeps each value: a default is evaluated when the lambda is made.


.. admonition:: Question 11
   :class: hint

   With ``@count_decoration`` above ``def one()``, the decorator runs each time ``one()`` is called.

.. dropdown:: Answer
   :class-container: sd-border-success

   **False**

   *Explanation:* The decorator runs once, when the ``def`` runs. Three calls of ``one()`` after it do not call ``count_decoration`` again. Only the wrapper it returns runs at each call.


.. admonition:: Question 12
   :class: hint

   ``sorted(items, key=len())`` and ``sorted(items, key=len)`` do the same.

.. dropdown:: Answer
   :class-container: sd-border-success

   **False**

   *Explanation:* ``len()`` is a call with no argument, and it raises ``TypeError: len() takes exactly one argument (0 given)`` before ``sorted()`` runs. ``key=len`` passes the function itself.


.. admonition:: Question 13
   :class: hint

   The body of a lambda can be an assignment such as ``x = 1``.

.. dropdown:: Answer
   :class-container: sd-border-success

   **False**

   *Explanation:* A lambda's body is one expression, and an assignment is a statement: ``lambda: x = 1`` is a ``SyntaxError``. Use ``def`` when the function needs statements.


.. admonition:: Question 14
   :class: hint

   A closure keeps the value its enclosing variable had when the inner function was defined.

.. dropdown:: Answer
   :class-container: sd-border-success

   **False**

   *Explanation:* A closure keeps the variable, in a cell, not a copy of its value. If the enclosing call sets ``k = 1``, defines ``get()``, then sets ``k = 2``, ``get()`` returns 2.
