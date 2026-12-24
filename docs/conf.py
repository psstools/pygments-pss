# Configuration file for the Sphinx documentation builder.

project = 'pygments-pss'
copyright = '2026, Matthew Ballance'
author = 'Matthew Ballance'

# The `pss` listings are highlighted by the installed pygments-pss, which
# registers itself: there is nothing to configure for it here.
extensions = ['myst_parser']
myst_heading_anchors = 3

# Working notes: kept in the repo, not published.
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store', 'design']

html_theme = 'furo'
html_baseurl = 'https://psstools.github.io/pygments-pss/'
