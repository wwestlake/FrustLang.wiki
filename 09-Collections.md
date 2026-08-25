# Collections

`Vector<T>` is Frust's growable array — a compiler built-in (not written in terms of user-facing generics), backed by `malloc`/`realloc` with real amortized doubling growth.

```frust
let v: Vector<i64> = Vector::new();
v.push(100);
v.push(200);

let first: i64 = v.get(0);   // 100
let second: i64 = v[1];      // 200 - bracket read also works
```

The element type has to come from the `let`'s own type annotation (`Vector<i64>`) — `Vector::new()` on its own has no way to know what `T` is, since Frust has no type inference.

## What's supported today

`.push(x)`, `.len()`, `.get(i)`, and `v[i]` (bracket read). **Bracket *write*** (`v[i] = x`) isn't implemented yet — build a vector with `.push()`, read it back with `.get()`/`v[i]`, but there's no in-place element mutation via brackets yet. A real, deliberately scoped-out follow-on, not silently missing.

## Next

[Result and Option](10-Result-and-Option)
