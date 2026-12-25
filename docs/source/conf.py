import os, sys
from datetime import date

project = "ENPM605 Spring 2027"
author = "Z. Kootbally"
copyright = f"{date.today().year}, {author}"
release = "v1.0"

extensions = [
    "myst_parser",
    "sphinx.ext.autosummary",
    "sphinxcontrib.mermaid",
    "sphinx_autodoc_typehints",
    "sphinx_copybutton",
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.intersphinx",
    "sphinx_design",
    "sphinx_proof",
    "sphinx.ext.todo",
    "sphinx.ext.mathjax",
    "sphinx.ext.viewcode",
]

plantuml = "https://www.plantuml.com/plantuml/png/"
plantuml_output_format = "png"

# Prerender options for better performance
katex_prerender = True

intersphinx_mapping = {
    "python": ("https://docs.python.org/3", None),
}
proof_numbered = {
    "theorem": True,
    "lemma": True,
    "algorithm": True,
    "example": False,
}

todo_include_todos = True

templates_path = ["_templates"]
# ---------------------------------------------------------------------------
# Since 2026-12-21 no lecture is published as documentation pages, as in
# ENPM663: each lecture is offered as an animated slide deck, linked from
# lectures/index.rst when it is posted (the decks go in _static/decks).
# The lecture, references and index pages of every lecture are hidden,
# and stay on disk. Each lecture keeps its exercises page
# (lN_exercises.rst) and, since 2026-12-24, its self-check quiz
# (lN_quiz.rst).
# The glossary shows only the lectures whose deck is posted: glossary.rst
# is written from glossary_all.rst (the full glossary, hidden here) by
# claude-spring2027/ENPM605/rtd/glossary_publish.py.
# ---------------------------------------------------------------------------
HIDDEN_LECTURES = list(range(1, 15))
HIDDEN_LECTURE_PAGES = ("index", "lecture", "references")

exclude_patterns = [
    f"lectures/lecture{n}/l{n}_{page}.rst"
    for n in HIDDEN_LECTURES
    for page in HIDDEN_LECTURE_PAGES
]
exclude_patterns += ["glossary/glossary_all.rst"]

# ---------------------------------------------------------------------------
# PyData Sphinx Theme
# ---------------------------------------------------------------------------
html_theme = "pydata_sphinx_theme"
html_last_updated_fmt = "%b %d, %Y"

html_theme_options = {
    # Logo (place files in _static/images/)
    "logo": {
        # No text: the logo already says ENPM605, and both linked to the home page.
        "alt_text": "ENPM605 Spring 2027, home",
        "image_light": "_static/images/enpm605_logo_light.svg",
        "image_dark": "_static/images/enpm605_logo_dark.svg",
    },
    # Header / navbar icon links
    "icon_links": [
        {
            "name": "GitHub",
            "url": "https://github.com/rubixcubic/enpm605-spring-2027-rtd",
            "icon": "fa-brands fa-github",
            "type": "fontawesome",
        },
    ],
    "back_to_top_button": True,
    "header_links_before_dropdown": 8,
    # Light/dark mode toggle
    "navbar_end": ["theme-switcher", "navbar-icon-links"],
    # Navigation
    "navigation_depth": 3,
    "show_nav_level": 1,
    # Right-hand "On this page" TOC. The theme marks lists visible while
    # `level <= show_toc_level + 1`, so 0 means only the outermost level is
    # shown. Deeper levels appear as you scroll, via the theme's
    # `.bd-toc .nav > .active > ul` rule driven by scrollspy.
    # On this site that gives: the H1 parts on multi-part pages, and the H2
    # sections on ordinary single-title pages. Raise to 1 to also expand one
    # level by default.
    "show_toc_level": 0,
    "show_prev_next": True,
    # Footer
    # "footer_start": ["copyright"],
    "footer_start": ["copyright", "last-updated"],
    "footer_end": ["theme-version"],
    # "footer_end": ["custom-footer"],
    # "footer_end": [],
    # Syntax highlighting for light and dark modes
    "pygments_light_style": "xcode",
    "pygments_dark_style": "github-dark",
}

# Edit on GitHub button
html_context = {
    "github_user": "rubixcubic",
    "github_repo": "enpm605-spring-2027-rtd",
    "github_version": "main",
    "doc_path": "docs/source",
    "default_mode": "dark",
}

# ---------------------------------------------------------------------------
# Left bar of the Lectures pages: one row per lecture, with its deck, its
# exercises and its quiz (_templates/lecture-links.html). A row links what
# exists on disk: a deck in _static/decks, an exercises page, a quiz page.
# Posting a deck or writing a page needs no change here.
# ---------------------------------------------------------------------------
def _lecture_links():
    from pathlib import Path

    src = Path(__file__).parent
    rows = []
    for n in range(1, 15):
        deck = f"_static/decks/L{n}_interactive.html"
        row = {"n": n, "deck": deck if (src / deck).is_file() else ""}
        for page in ("exercises", "quiz"):
            doc = f"lectures/lecture{n}/l{n}_{page}"
            row[page] = doc if (src / f"{doc}.rst").is_file() else ""
        rows.append(row)
    return rows


html_context["lecture_links"] = _lecture_links()
html_sidebars = {"lectures/**": ["lecture-links"]}

numfig = True
numfig_format = {
    "pseudocode": "Algorithm %s",
}

html_static_path = ["_static"]
master_doc = "index"

# Loaded without `defer` so the stored sidebar state is applied before the
# first paint; see _static/sidebar-persist.js.
html_js_files = [
    ("sidebar-persist.js", {"defer": None}),
    # Shape of the Read the Docs version menu; see the file's header.
    ("flyout-style.js", {"defer": "defer"}),
]

html_css_files = [
    "https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css",
        "my.css",
]


# ---------------------------------------------------------------------------
# A lecture's page is its deck (2026-12-24). The lecture pages are hidden
# above, so lectures/lectureN/lN_lecture.html would not exist. After the
# build, this hook writes that page for each of the 14 lectures:
#   - the deck is posted (_static/decks/LN_interactive.html exists): the
#     page opens the deck at once;
#   - the deck is not posted yet: the page says so and links the schedule.
# A new deck needs no change here: copy it to _static/decks and build.
# ---------------------------------------------------------------------------
_OPEN_DECK = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<title>ENPM605 Lecture {n}: the deck</title>
<meta http-equiv="refresh" content="0; url={url}">
<link rel="canonical" href="{url}">
<script>location.replace("{url}");</script>
</head><body>
<p><a href="{url}">Open the deck of Lecture {n}</a></p>
</body></html>
"""
_NOT_POSTED = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ENPM605 Lecture {n}: not posted yet</title>
<style>body{{font:18px/1.5 system-ui,sans-serif;max-width:40em;margin:15vh auto;padding:0 1em}}</style>
</head><body>
<h1>Lecture {n}</h1>
<p>The deck of Lecture {n} is not posted yet. It is posted when its slides are ready.</p>
<p><a href="../index.html">Back to the schedule of lectures</a></p>
</body></html>
"""


def _write_lecture_pages(app, exception):
    if exception is not None or app.builder.format != "html":
        return
    from pathlib import Path

    for n in range(1, 15):
        deck = Path(app.srcdir) / "_static" / "decks" / f"L{n}_interactive.html"
        page = Path(app.outdir) / "lectures" / f"lecture{n}" / f"l{n}_lecture.html"
        page.parent.mkdir(parents=True, exist_ok=True)
        if deck.is_file():
            page.write_text(_OPEN_DECK.format(n=n, url=f"../../_static/decks/{deck.name}"))
        else:
            page.write_text(_NOT_POSTED.format(n=n))


def setup(app):
    app.connect("build-finished", _write_lecture_pages)
