# Terminal and Python

## In a terminal

`pygmentize` comes with Pygments. It recognizes `.pss` files by name:

```console
$ pygmentize uart.pss
```

```{image} images/terminal.png
:alt: The output of pygmentize uart.pss, with keywords, type names, strings and numbers in color
:width: 520px
```

Name the language when the source comes from a pipe, and pick a formatter for a
terminal with 256 colors:

```console
$ cat uart.pss | pygmentize -l pss -f terminal256
```

To page through a file in color:

```console
$ pygmentize uart.pss | less -R
```

## To an HTML file

Write a complete page, with its styles:

```console
$ pygmentize -f html -O full,style=friendly -o uart.html uart.pss
```

Or write only the listing, to put in a page of your own, and the stylesheet it
needs:

```console
$ pygmentize -f html -o uart.html uart.pss
$ pygmentize -S friendly -f html > pygments.css
```

`pygmentize -L styles` lists the styles.

## Options

`-P` sets a [lexer option](reference.md#options):

```console
$ pygmentize -P builtins=False uart.pss
```

## From Python

```python
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_by_name

source = "component pss_top { }"
print(highlight(source, get_lexer_by_name("pss"), HtmlFormatter()))
```

This prints an HTML `div` whose `span` elements carry the Pygments classes.
Options are arguments of `get_lexer_by_name`:

```python
lexer = get_lexer_by_name("pss", builtins=False)
```
