# Sphinx

Install pygments-pss in the environment that runs `sphinx-build`. No entry in
`conf.py` is needed.

## reStructuredText

Name the language in a `code-block`:

```rst
.. code-block:: pss

   component pss_top { }
```

Include a file, with line numbers and an emphasized line:

```rst
.. literalinclude:: uart.pss
   :language: pss
   :linenos:
   :emphasize-lines: 5
```

It renders like this:

```{literalinclude} examples/uart.pss
:language: pss
:linenos:
:emphasize-lines: 5
:lines: 1-13
```

If most listings on a page are PSS, make it the default for that page:

```rst
.. highlight:: pss
```

## Markdown

With [MyST](https://myst-parser.readthedocs.io/), use a fence:

````markdown
```pss
component pss_top { }
```
````

## Options

Pass [lexer options](reference.md#options) in `conf.py`:

```python
highlight_options = {"pss": {"builtins": False}}
```

To build in CI or on Read the Docs, add `pygments-pss` to the requirements of the
documentation build. Without it, Sphinx warns that the lexer name `pss` is not
known and shows the listing as plain text.
