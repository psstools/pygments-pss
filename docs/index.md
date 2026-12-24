# pygments-pss

pygments-pss adds syntax highlighting for the Accellera Portable Test and
Stimulus Standard (PSS) to every tool that uses [Pygments](https://pygments.org):
Sphinx, MkDocs, the `pygmentize` command and your own Python programs. It is for
anyone who shows PSS source in documentation, on a web page or in a terminal.

```console
$ pip install pygments-pss
```

That is the whole setup: `pss` is now a language Pygments knows. This page is
built with Sphinx and pygments-pss, so this listing is its real output:

```{literalinclude} examples/uart.pss
:language: pss
:caption: uart.pss
```

## Where to go next

- [Sphinx](sphinx.md): code blocks, included files, Markdown pages.
- [MkDocs](mkdocs.md): the extension to turn on, with two themes.
- [Terminal and Python](terminal.md): `pygmentize`, HTML files, the Python API.
- [Reference](reference.md): options, what each construct is highlighted as, and
  known limits.

## Supported standard

The lexer covers **PSS 3.1**, including annotations, monitors, behavioral
coverage and triple-quoted target templates. Source written for earlier
revisions is highlighted too. The lexer colors text and does not check it:
invalid PSS is still highlighted. Use
[pssparser](https://psstools.github.io/pssparser/) to find errors.

pygments-pss needs Python 3.9 or later and Pygments 2.14 or later, and nothing
else.

```{toctree}
:maxdepth: 1
:caption: Contents
:hidden:

sphinx
mkdocs
terminal
reference
```

## Related tools

- [sphinx-pss](https://psstools.github.io/sphinx-pss/): documents PSS models in
  Sphinx, from their source and doc comments.
- [VS Code PSS support](https://psstools.github.io/vscode-pss-support/):
  highlighting, diagnostics and navigation in the editor.
- [pssfmt](https://psstools.github.io/pssfmt/): formats PSS source.
- [pssparser](https://psstools.github.io/pssparser/): checks PSS source.
- [All psstools projects](https://psstools.github.io/)
