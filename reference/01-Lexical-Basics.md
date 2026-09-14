# Chapter 1: Lexical Basics

## Comments

```frust
// This is a line comment

/* This is a
   block comment */
```

## Identifiers

Identifiers start with a letter or underscore, followed by letters, digits, or underscores.

```
my_variable
Vec3f
_internal
count2
```

## Keywords

The following identifiers are reserved:

```
fn  extern  entry  use  import
if  else  while  loop  for  break  continue
impl  interface  manifest  self  pub  unsafe
let  mut  return
struct  enum  type  match
effect  perform  handle  resume  with
component  node  pure  callable  in  out
build_time  quote  unquote
as  own  shared  weak  raw
true  false  _
```

## Literals

### Integer literals

```frust
42
0
1000000
```

### Float literals

```frust
3.14
0.0
1.0
-2.5
```

### String literals

```frust
"hello"
"line one\nline two"
"path\\to\\file"
"he said \"yes\""
```

Supported escape sequences: `\n` `\t` `\\` `\"`

### Boolean literals

```frust
true
false
```

## Operators

### Binary operators (lowest to highest precedence)

| Operator | Meaning |
|---|---|
| `\|` | Bitwise OR |
| `^` | Bitwise XOR |
| `&` | Bitwise AND |
| `==` `!=` | Equality |
| `<` `>` `<=` `>=` | Comparison |
| `<<` `>>` | Bit shift |
| `+` `-` | Addition, subtraction |
| `*` `/` `%` | Multiplication, division, remainder |
| `as` | Type cast |

### Unary operators

| Operator | Meaning |
|---|---|
| `-` | Negation |
| `!` | Logical NOT |
| `*` | Dereference |

### Assignment

```frust
x = expr
```

### Path operators

| Operator | Meaning |
|---|---|
| `.` | Field or method access |
| `::` | Path separator |
| `::<` | Turbofish (generic type argument) |
| `..` | Range (used in `for` loops) |

### Punctuation

`{` `}` `(` `)` `[` `]` `,` `;` `:`  `->` `=>`
