====================================================
References
====================================================

.. dropdown:: Lecture 5
    :class-container: sd-border-secondary
    :open:

    .. card::
        :class-card: sd-border-secondary

        **ENPM605 L5: Functions, Part II**

        Covers programming styles, pure functions, and immutability;
        functions as values, key functions, ``map()``, and ``filter()``;
        lambda functions and closures; decorators, ``functools.wraps``,
        and decorators that take an argument; callbacks; and
        ``functools.partial``.


.. dropdown:: Course
    :class-container: sd-border-secondary

    .. grid:: 1 1 2 2
        :gutter: 2

        .. grid-item-card:: Course code repository
            :link: https://github.com/rubixcubic/enpm605-spring-2027-python
            :class-card: sd-border-secondary

            The Lecture 5 programs are in the ``lecture5/`` folder.

        .. grid-item-card:: Memory reading
            :link: /reading_material/memory/mem_index
            :link-type: doc
            :class-card: sd-border-secondary

            "Measuring Memory": a list of floats against a NumPy array.
            In Lecture 6 we build on it.


.. dropdown:: Functions as Values
    :class-container: sd-border-secondary

    .. grid:: 1 1 2 2
        :gutter: 2

        .. grid-item-card:: Functional Programming HOWTO
            :link: https://docs.python.org/3.12/howto/functional.html
            :class-card: sd-border-secondary

            Functions as values, ``map()``, ``filter()``, and lambdas.

        .. grid-item-card:: Glossary: key function
            :link: https://docs.python.org/3.12/glossary.html#term-key-function
            :class-card: sd-border-secondary

            What ``sorted()``, ``min()``, and ``max()`` do with ``key=``.

        .. grid-item-card:: Built-in Functions: sorted()
            :link: https://docs.python.org/3.12/library/functions.html#sorted
            :class-card: sd-border-secondary

            ``sorted()`` returns a new list, and takes ``key=`` and
            ``reverse=``.


.. dropdown:: Lambda Functions and Closures
    :class-container: sd-border-secondary

    .. grid:: 1 1 2 2
        :gutter: 2

        .. grid-item-card:: Python Tutorial: Lambda Expressions
            :link: https://docs.python.org/3.12/tutorial/controlflow.html#lambda-expressions
            :class-card: sd-border-secondary

            The ``lambda`` syntax.

        .. grid-item-card:: Programming FAQ: Lambdas Defined in a Loop
            :link: https://docs.python.org/3.12/faq/programming.html#why-do-lambdas-defined-in-a-loop-with-different-values-all-return-the-same-result
            :class-card: sd-border-secondary

            Why functions made in a loop read the loop variable late.

        .. grid-item-card:: PEP 8: Programming Recommendations
            :link: https://peps.python.org/pep-0008/#programming-recommendations
            :class-card: sd-border-secondary

            Use a ``def`` statement, not an assignment of a ``lambda``.


.. dropdown:: Decorators
    :class-container: sd-border-secondary

    .. grid:: 1 1 2 2
        :gutter: 2

        .. grid-item-card:: Python Glossary: decorator
            :link: https://docs.python.org/3.12/glossary.html#term-decorator
            :class-card: sd-border-secondary

            A function that returns another function, applied with the
            ``@`` syntax.

        .. grid-item-card:: Python Library: functools.wraps
            :link: https://docs.python.org/3.12/library/functools.html#functools.wraps
            :class-card: sd-border-secondary

            Copies the name, the docstring, and other attributes of the
            wrapped function to the wrapper.

        .. grid-item-card:: PEP 318: Decorators for Functions and Methods
            :link: https://peps.python.org/pep-0318/
            :class-card: sd-border-secondary

            The proposal that added the ``@`` syntax.


.. dropdown:: Callbacks and Partial Functions
    :class-container: sd-border-secondary

    .. grid:: 1 1 2 2
        :gutter: 2

        .. grid-item-card:: Glossary: callback
            :link: https://docs.python.org/3.12/glossary.html#term-callback
            :class-card: sd-border-secondary

            A function passed as an argument, to be called later.

        .. grid-item-card:: functools.partial
            :link: https://docs.python.org/3.12/library/functools.html#functools.partial
            :class-card: sd-border-secondary

            A new callable with some arguments filled in.
