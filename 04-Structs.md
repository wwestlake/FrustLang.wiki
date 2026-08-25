# Structs

## Declaring and constructing

```frust
struct Point { x: i64, y: i64 }

fn main() -> i64 = {
    let p: Point = Point { x: 3, y: 4 };
    0
}
```

Field access is `.`, exactly as you'd expect: `p.x`, `p.y`.

## Structs are always pointer-represented

This is worth knowing up front, because it explains some things you'll see elsewhere: every struct value in Frust — whether it's a plain `let`-bound local, one returned from a function, or one wrapped in `own`/`shared` — is represented as a pointer under the hood, never as an inline aggregate value. You don't write anything differently because of this; it's mentioned here because it's *why* [Memory and Ownership](06-Memory-and-Ownership)'s `own`/`shared`/`raw` keywords exist and behave the way they do — they're all about *where* that pointer's storage lives and *who's responsible for it*, not about switching between "value" and "pointer" semantics the way some other languages' smart pointers do.

## Factory functions

Returning a struct from a function works exactly like you'd expect:

```frust
fn make_point(x: i64, y: i64) -> Point = {
    Point { x: x, y: y }
}

fn main() -> i64 = {
    let p: Point = make_point(3, 4);
    // p.x == 3, p.y == 4
    0
}
```

(This exact pattern used to silently corrupt its returned values — a real bug found and fixed while this tutorial was being written. If you're on a build from before 2026-08-24, update.)

## Next

[Control Flow](05-Control-Flow)
