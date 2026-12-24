====================================================
Glossary
====================================================

This glossary covers the key terms of ENPM605, grouped by the lecture that
introduces them and sorted A to Z within each lecture. Click a lecture in the
right panel to jump to its terms. A term that a later lecture uses again is
listed at the end of that lecture's section. Terms are added as each lecture
is posted.

.. only:: html

   .. raw:: html

      <div id="glossary-search-wrap" style="margin: 1.2em 0 0.6em 0;">
        <input
          id="glossary-search"
          type="search"
          placeholder="Filter terms..."
          autocomplete="off"
          spellcheck="false"
          style="
            width: 100%;
            max-width: 480px;
            padding: 0.45em 0.75em;
            font-size: 1em;
            border: 1px solid #ccc;
            border-radius: 4px;
            box-sizing: border-box;
          "
        />
        <span
          id="glossary-search-count"
          style="margin-left: 0.8em; font-size: 0.88em; color: #666;"
        ></span>
      </div>
      <div id="glossary-letters" aria-label="Show the terms that start with a letter"
           style="display: flex; flex-wrap: wrap; gap: 0.3em; margin: 0 0 1.4em 0;"></div>

      <style>
        #glossary-letters button {
          min-width: 2em;
          padding: 0.15em 0.45em;
          font: inherit;
          font-size: 0.95em;
          color: var(--pst-color-primary, #2f6fb5);
          background: transparent;
          border: 1px solid var(--pst-color-border, #ccc);
          border-radius: 4px;
          cursor: pointer;
        }
        #glossary-letters button.active {
          color: var(--pst-color-background, #fff);
          background: var(--pst-color-primary, #2f6fb5);
          border-color: var(--pst-color-primary, #2f6fb5);
        }
      </style>

      <script>
      (function () {
        /* The search box filters by text; a letter button shows the terms
           that start with that letter, across all lectures. Both apply
           together. A lecture section with no matching term is hidden. */
        function initGlossarySearch() {
          var input   = document.getElementById('glossary-search');
          var count   = document.getElementById('glossary-search-count');
          var letters = document.getElementById('glossary-letters');
          if (!input) return;
          var letter = '';

          function firstLetter(dt) {
            var m = dt.textContent.trim().match(/[a-z]/i);
            return m ? m[0].toUpperCase() : '';
          }

          /* One button per letter that starts a term, plus "All". */
          var present = {};
          document.querySelectorAll('dl.glossary dt').forEach(function (dt) {
            var c = firstLetter(dt);
            if (c) present[c] = true;
          });
          function addButton(label, value) {
            var btn = document.createElement('button');
            btn.type = 'button';
            btn.textContent = label;
            btn.dataset.letter = value;
            if (value === '') btn.classList.add('active');
            btn.addEventListener('click', function () {
              letter = value;
              letters.querySelectorAll('button').forEach(function (b) {
                b.classList.toggle('active', b.dataset.letter === letter);
              });
              run();
            });
            letters.appendChild(btn);
          }
          addButton('All', '');
          Object.keys(present).sort().forEach(function (c) { addButton(c, c); });

          function run() {
            var query = input.value.trim().toLowerCase();
            var filtering = query !== '' || letter !== '';
            var visible = 0;

            document.querySelectorAll('dl.glossary dt').forEach(function (dt) {
              var match = (!query || dt.textContent.toLowerCase().indexOf(query) !== -1)
                       && (!letter || firstLetter(dt) === letter);
              dt.style.display = match ? '' : 'none';
              var node = dt.nextElementSibling;
              while (node && node.tagName === 'DD') {
                node.style.display = match ? '' : 'none';
                node = node.nextElementSibling;
              }
              if (match) visible++;
            });

            /* Each lecture section: hide it when nothing in it matches, and
               hide its "Also used here" line while a filter is on. */
            document.querySelectorAll('section > h2').forEach(function (h2) {
              var section = h2.parentElement;
              var dts = section.querySelectorAll('dl.glossary dt');
              var any = Array.prototype.some.call(dts, function (dt) {
                return dt.style.display !== 'none';
              });
              section.style.display = (!filtering || any) ? '' : 'none';
              section.querySelectorAll('dl.glossary').forEach(function (dl) {
                dl.style.display = (!filtering || any) ? '' : 'none';
              });
              section.querySelectorAll('p.glossary-also').forEach(function (p) {
                p.style.display = filtering ? 'none' : '';
              });
            });

            count.textContent = filtering
              ? (visible === 1 ? '1 term found' : visible + ' terms found')
              : '';
          }

          input.addEventListener('input', run);
          input.addEventListener('keydown', function (e) {
            if (e.key === 'Escape') { input.value = ''; run(); input.blur(); }
          });
        }

        if (document.readyState === 'loading') {
          document.addEventListener('DOMContentLoaded', initGlossarySearch);
        } else {
          initGlossarySearch();
        }
      })();
      </script>

----


.. _g-l1:

L1: Course Introduction and How Python Works
============================================

.. glossary::

   Bytecode
      The low-level instructions CPython's compiler produces from a program and its interpreter loop executes. (:doc:`L1 </lectures/index>`)

   CPython
      The reference implementation of Python, written in C. The ``python3`` on Ubuntu is CPython. (:doc:`L1 </lectures/index>`)

   Formatter
      A tool that rewrites the layout of code (spaces, line breaks) without changing what it does. Ruff includes one. (:doc:`L1 </lectures/index>`)

   Immutable
      Describes an object that cannot change after it is created, such as an ``int``, a ``str``, or a ``tuple``. (:doc:`L1 </lectures/index>`)

   Keyword
      A word with a special meaning in Python, such as ``class`` or ``if``, that cannot be a variable name. A soft keyword, such as ``match``, is a keyword only in some places. (:doc:`L1 </lectures/index>`)

   Linter
      A tool that reads code and reports likely errors and style problems without running it. Ruff includes one. (:doc:`L1 </lectures/index>`)

   Mutable
      Describes an object that can change in place, such as a ``list``, a ``dict``, or a ``set``. (:doc:`L1 </lectures/index>`)

   Object identity
      The integer ``id()`` returns for an object. It stays the same while the object exists; in CPython it is the memory address. (:doc:`L1 </lectures/index>`)

   uv
      A tool that creates Python virtual environments and installs packages. The course uses version 0.13.0. (:doc:`L1 </lectures/index>`)

   Virtual environment
      A folder (``.venv``) with its own Python packages, separate from the system's. The course environment also sees Ubuntu's packages. (:doc:`L1 </lectures/index>`)


.. _g-memory:

Reading: Memory
===============

.. glossary::

   Call frame
      The record of one function call in progress: its local namespace and where it returns. Discarded when the call returns. (:doc:`Memory </reading_material/memory/mem_lecture>`)

   Cycle collector
      The part of CPython (the ``gc`` module) that frees groups of objects that refer only to each other. (:doc:`Memory </reading_material/memory/mem_lecture>`)

   Deep copy
      A copy that also copies the objects inside, made with ``copy.deepcopy()``. (:doc:`Memory </reading_material/memory/mem_lecture>`)

   Heap
      The memory CPython manages for itself while the program runs. Every Python object lives there. (:doc:`Memory </reading_material/memory/mem_lecture>`)

   Immortal object
      In CPython 3.12, an object that is never freed, such as ``None``; its reference count stays at a fixed large value. (:doc:`Memory </reading_material/memory/mem_lecture>`)

   Namespace
      A table that maps names to objects: the module's global names, a call's local names, or the built-in names. (:doc:`Memory </reading_material/memory/mem_lecture>`)

   Reference
      How a name, a container slot, or another object points to an object. (:doc:`Memory </reading_material/memory/mem_lecture>`)

   Reference count
      The number of references to an object. CPython frees the object when it reaches zero. (:doc:`Memory </reading_material/memory/mem_lecture>`)

   Shallow copy
      A new container whose slots refer to the same objects as the original, made with ``copy.copy()``. (:doc:`Memory </reading_material/memory/mem_lecture>`)
