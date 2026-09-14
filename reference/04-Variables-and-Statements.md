# Chapter 4: Variables and Statements

## Let Bindings

Variables are declared with `let`. The type annotation is optional when the type is clear:

```frust
let x: i64 = 42;
let name: String = "Alice";
let ratio: f32 = 0.5;
```

## Mutable Bindings

By default bindings are immutable. Use `mut` for a mutable variable:

```frust
let mut count: i64 = 0;
count = count + 1;
```

## Assignment

Assignment is an expression:

```frust
x = 10;
v.x = 1.0;
buf[0] = 42;
```

## Semicolons

Inside a block, statements require `;` except the last (trailing) expression,
which becomes the block's value:

```frust
fn example() -> i64 = {
    let a: i64 = 10;
    let b: i64 = 20;
    a + b          // no semicolon — this is the return value
}
```

If you put `;` after the last expression, the block returns nothing (unit):

```frust
fn side_effect() = {
    frust_print_str("done\n");   // semicolon — discards the value
}
```

## Return

Early return uses the `return` keyword:

```frust
fn first_positive(a: i64, b: i64) -> i64 = {
    if (a > 0) {
        return a
    };
    b
}
```

## Top-Level Statements

At the top level (outside any function) bare statements are also valid,
primarily for REPL use. They require `;` unless they are the single last item:

```frust
let x: i64 = 42;
x * 2
```
