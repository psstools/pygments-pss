# MkDocs

Install pygments-pss in the environment that runs `mkdocs`. MkDocs uses Pygments
only when a highlighting extension is on, so check `mkdocs.yml` for one.

## Material theme

```yaml
theme:
  name: material
markdown_extensions:
  - pymdownx.highlight
  - pymdownx.superfences
```

A page built with these settings:

```{image} images/material.png
:alt: A page in the Material theme with a highlighted PSS listing
```

## Default theme

The default theme highlights in the browser with highlight.js, which has no PSS.
Turn that off and use Pygments through `codehilite`:

```yaml
theme:
  name: mkdocs
  highlightjs: false
markdown_extensions:
  - codehilite
```

`codehilite` writes CSS classes, so the site also needs a Pygments stylesheet.
Write one into `docs/`:

```console
$ pygmentize -S friendly -f html -a .codehilite > docs/pygments.css
```

and add it to `mkdocs.yml`:

```yaml
extra_css:
  - pygments.css
```

A page built with these settings:

```{image} images/mkdocs.png
:alt: A page in the default MkDocs theme with a highlighted PSS listing
```

## Write a listing

With either theme, use a `pss` fence:

````markdown
```pss
component pss_top {
    action entry_a { }
}
```
````

## Options

`pymdownx.highlight` takes [lexer options](reference.md#options) through a
language name you choose. Listings fenced as `pss-plain` then use them:

```yaml
markdown_extensions:
  - pymdownx.highlight:
      extend_pygments_lang:
        - name: pss-plain
          lang: pss
          options:
            builtins: false
  - pymdownx.superfences
```
