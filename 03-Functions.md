# Functions

## Basic syntax

```frust
fn add(a: i64, b: i64) -> i64 = {
    a + b
}
```

Every function needs its parameter types and return type written out explicitly — Frust has no type inference for function signatures. The `=` before the body is required; the body itself is a block whose final expression is the return value (no `return` keyword needed for the common case, though `return expr;` also works for an early exit).

Calling it is exactly what you'd expect:

```frust
let sum: i64 = add(2, 3); // 5
```

## No overloading, one name per pod

A function name has to be unique across everything compiled together in one program (see the [Standard Library](07-Standard-Library) page for why this matters once you're pulling in multiple files) — there's no overload resolution by parameter types.

## `extern fn`

A function declared `extern fn` has no body — it's a promise that something with that exact name and signature exists elsewhere (a C runtime function, something the host application registers, or another file in the same compiled unit). You've already seen this: `extern fn frust_print_str(val: String);` from the Getting Started page.

## What's next

Functions that return more than one primitive value need a real type to carry them — that's [Structs](04-Structs).
