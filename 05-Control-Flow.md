# Control Flow

Frust has `if`/`else`/`else if` and `while` — no `for`, no `match` (real pattern matching is a planned, not-yet-built feature — see [LANGUAGE_GAPS.md](https://github.com/wwestlake/FrustLang/blob/master/projects/01_language_paradigms/02_functional/LANGUAGE_GAPS.md)).

## if / else if / else

`if` is an expression — it produces a value, so it's naturally usable as a function's return value:

```frust
fn classify(n: i64) -> i64 = {
    if (n < 0) {
        -1
    } else if (n == 0) {
        0
    } else {
        1
    }
}
```

**A bare (unparenthesized) `if` condition can be ambiguous** with struct-literal syntax (`TypeName { field: value }`) — if your condition is a single identifier or a negation directly followed by `{`, wrap it in parentheses (`if (some_bool) { ... }`, not `if some_bool { ... }`) to avoid a confusing parse error. It's a known, real quirk, not a style preference.

## while

```frust
let mut i: i64 = 0;
let mut sum: i64 = 0;
while (i < 5) {
    sum = sum + i;
    i = i + 1;
};
```

## Every statement needs a trailing `;` — except the last one in a block

This trips people up coming from other languages: **every statement in a block ends with `;`, including `if`/`while` when they're used as a statement rather than the block's final value.** Only the very last expression in a block is written without one — that's what makes it the block's value (this is what let `classify` above return its `if` chain's result with no `return` keyword).

So in the `while` example above, the `;` right after the loop's closing `}` is required — it's not optional punctuation, the parser is genuinely expecting it, because more statements (or nothing) follow. If the `while` loop were the very last thing in its enclosing block, it wouldn't need one.

## Next

[Memory and Ownership](06-Memory-and-Ownership) — `own`, `shared`, and how Frust manages memory without a garbage collector.
