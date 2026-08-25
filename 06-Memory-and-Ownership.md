# Memory and Ownership

Frust has no garbage collector. Instead, every struct construction is prefixed with one of three keywords that say who's responsible for its storage: `own`, `shared`, or `raw`. (A fourth, `weak`, is designed but not implemented yet — see [LANGUAGE_GAPS.md](https://github.com/wwestlake/FrustLang/blob/master/projects/01_language_paradigms/02_functional/LANGUAGE_GAPS.md).)

## `own` — single ownership

```frust
let a: own Point = own Point { x: 1, y: 2 };
```

`own` heap-allocates the struct. Right now, `own` does **not** automatically free its memory when it goes out of scope — that's a real, named, not-yet-built piece of the language (it needs move-tracking the compiler doesn't have yet: has this value been returned out, reassigned, passed elsewhere? Getting that wrong risks a double-free, which is worse than the leak it would replace). Today, `own` intentionally leaks rather than risk that — a deliberate, documented tradeoff, not an oversight.

## `shared` — real, deterministic reference counting

```frust
let c: shared Counter = shared Counter { value: 10 };
let d = c;  // retains - both c and d now reference the same instance, strong count 2
```

Unlike `own`, `shared` is fully implemented: a real strong reference count sits just before the struct's own data in memory. Rebinding a `shared` value (`let d = c;`) increments the count rather than making an independent copy; each `shared`-owning local is automatically dropped (decremented) when its scope ends, and the underlying memory is actually freed the instant the count hits zero. This has been stress-tested with real alloc/drop cycles (thousands of iterations) and real aliasing (two locals referencing the same instance, each dropped independently) — see LANGUAGE_GAPS.md #7 for the full verification detail.

Named limitation: a `shared` value returned *out* of the function that constructed it, or passed as a function parameter, isn't tracked by the receiving scope yet — the worst case there is a leak (the automatic drop simply doesn't happen), never a double-free or use-after-free. That "worst case is a leak, never corruption" stance is the deliberate, stated design philosophy behind every memory-safety tradeoff in this language so far.

## `raw` — an explicit, unmanaged pointer

```frust
let b: raw* Point = raw Point { x: 5, y: 6 };
```

Notice the asymmetry: the **type annotation** needs `raw* Point` (with the `*`, since `raw` in a type position is Frust's general raw-pointer-to-T syntax — the same `raw* T` used for pointer arithmetic, see [LANGUAGE_GAPS.md](https://github.com/wwestlake/FrustLang/blob/master/projects/01_language_paradigms/02_functional/LANGUAGE_GAPS.md) #1), but the **construction expression** is just `raw Point { ... }` (no `*`). `own` and `raw` construction currently behave identically at runtime — both just heap-allocate and hand you the pointer, no tracking — `raw` vs `own` is presently a documented intent distinction for you and future readers of the code, not something the compiler enforces differently yet.

## Plain struct literals

A struct literal with no `own`/`shared`/`raw` prefix (`Point { x: 3, y: 4 }`, as seen on the [Structs](04-Structs) page) also heap-allocates — it behaves like an implicit `own`. This is a deliberate safety fix: since every struct is pointer-represented (see the Structs page), a bare literal's storage has to survive at least as long as whatever holds the pointer, which stack allocation can't guarantee once the literal escapes its constructing function.

## Next

[Interfaces](07-Interfaces)
