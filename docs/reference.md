# Reference

## Language name

Pygments finds the lexer by the names `pss` and `portable-stimulus`, the file
pattern `*.pss` and the MIME type `text/x-pss`.

## Options

| Option | Type | Default | Effect |
| --- | --- | --- | --- |
| `docstrings` | bool | `True` | Highlight `///`, `//!`, `/** */` and `/*! */` as `Comment.Special`. A psstools convention rather than a PSS one; costs nothing for projects that do not use it. |
| `builtins` | bool | `True` | Highlight core-library names (Annex C: `std_pkg`, `executor_pkg`, `addr_reg_pkg`, `sync_pkg`) as `Name.Builtin`. |

Two more options are planned and do not exist yet: `dialect` (the standard, or the
extensions `pssparser` accepts) and `target_lexers` (highlight the body of a
target template as C, C++ or SystemVerilog).

## What gets highlighted

Each construct maps to a Pygments token, and the style you choose gives the token
its color.

| Construct | Token |
| --- | --- |
| `// …`, `/* … */` | `Comment.Single`, `Comment.Multiline` |
| `/// …`, `//! …`, `/** … */` | `Comment.Special` |
| `compile if` / `has` / `assert` | `Comment.Preproc` |
| Type-declaring and qualifier keywords | `Keyword.Declaration` |
| Built-in types | `Keyword.Type` |
| `true`, `false`, `null` | `Keyword.Constant` |
| `this`, `super` | `Name.Builtin.Pseudo` |
| `@ann`, `.field` in its parameters | `Name.Decorator`, `Name.Attribute` |
| Declared name after a declaration keyword, and its base type | `Name.Class` |
| `package a::b`, `import a::b::*` | `Name.Namespace` |
| `foo(` | `Name.Function` |
| Core-library names | `Name.Builtin` |
| `8'hFF`, `0xFF`, `0b1010`, `0755`, `42` | `Number.Hex` / `Bin` / `Oct` / `Integer`, by base |
| `1.5`, `2e6` | `Number.Float` |
| `"…"` / `"""…"""` | `String.Double` / `String.Heredoc` |
| `{{expr}}` / `{% … %}` in a template | `String.Interpol` / `Comment.Preproc`, with PSS tokens inside |

For example, with an annotation, a doc comment, numbers and a target template:

```{literalinclude} examples/tokens.pss
:language: pss
```

## Known limits

- **Whitespace-separated based literals are not supported.** The LRM permits `8'h FF`;
  supporting it costs a lookahead and risks mis-lexing `8'h` followed by an unrelated
  identifier. `8'hFF` is the supported form.
- **An escaped identifier runs to whitespace, so `\net1;` includes the semicolon.**
  That is Clause 4.3's rule, not a defect — the terminator is white space and nothing
  else. Write `\net1 ;` if you want the semicolon back.
- **A user-defined name that shadows a core-library name is highlighted as a builtin.**
  A `RegexLexer` has no scope information. Turn it off with `builtins=False`.
- **`numeric` is not treated as a keyword.** It appears in `pssparser`'s token list and
  in a damaged cell of the LRM's keyword table, but nowhere in the Annex B grammar.
  Highlighting a non-keyword is a visible error; missing one is mild.
- **Tool extensions are not keywords**: `pyimport`, `pyobj`, `from`, `init`, `option`
  are `pssparser` reservations, not PSS.
- **Template parameter brackets are not special.** `<` and `>` stay `Operator`;
  distinguishing them from comparison needs a parser. One consequence: a templated
  declaration's base type (`struct s<type T> : base_s`) is not highlighted as a class.
- **A `typedef`'s declared name** is an ordinary `Name`, because in `typedef bit[3:0]
  nibble_t;` the name comes after an arbitrary type expression.
