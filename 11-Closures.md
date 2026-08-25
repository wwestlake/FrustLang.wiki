# Closures

```frust
let base: i64 = 10;
let add_base = |n: i64| -> i64 { n + base };

add_base(5);  // 15 - base was captured from the surrounding scope
```

Syntax: parameters between `|`/`|` (note this is a single bar, not `||`  — Frust doesn't have a `||` token at all, even for boolean OR, so don't reach for double-pipe by habit), a `->` return type, then a plain `{ }` body — no `=` before the body here, unlike named functions.

## Capture is by value, at creation time

Whatever a closure references from its enclosing scope gets copied into its own heap-allocated environment at the moment the closure literal is written — not re-read live from the original variable later. In practice this reads exactly like you'd expect (the `add_base`/`scaled` example above), since neither `base` nor `factor` change after the closures are created.

## Named, current limitations

- **A closure must be bound to a name via `let` before it's called.** `|x: i64| -> i64 { x + 1 }(5)` (calling a closure literal immediately, with no `let`) isn't wired up yet.
- **No shadowing awareness in capture analysis.** If a closure's own body declares a `let` reusing an outer variable's name, it gets misidentified as referencing the outer capture. Avoid reusing captured names for locals declared inside a closure body.
- **A closure can't itself `perform` an effect** (Frust's algebraic-effects feature) — that machinery isn't wired up for closure bodies.
- **A function parameter typed as "a closure"** isn't supported yet — closures can be created and called by name, but you can't yet write a function that accepts one as an argument.

## Next

[Live Metaprogramming](12-Metaprogramming)
