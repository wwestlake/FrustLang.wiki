# Chapter 12: Closures

## Closure Syntax

A closure is an anonymous function that can capture variables from its enclosing scope:

```frust
|param: Type, param: Type| -> ReturnType { body }
```

Zero-parameter closure:

```frust
|| -> i64 { 42 }
```

## Let-Binding

Closures must be bound to a named `let` variable to be called:

```frust
let double: |i64| -> i64 = |x: i64| -> i64 { x * 2 };
let result: i64 = double(21);   // 42
```

## Capture

Closures capture variables from the surrounding scope **by value** (copied at construction time):

```frust
let base: i64 = 10;
let add_base: |i64| -> i64 = |x: i64| -> i64 { x + base };

let result: i64 = add_base(5);   // 15
```

Each closure captures its own independent copy of the captured values.

## Multiple Captures

```frust
let scale: f32 = 2.0;
let offset: f32 = 1.0;

let transform: |f32| -> f32 = |x: f32| -> f32 {
    x * scale + offset
};

let y: f32 = transform(3.0);   // 7.0
```

## Known Limitations

- **By-value only**: capture is always a copy. There is no by-reference capture.
- **Named bindings only**: immediately-invoked closures (`|x| {...}(5)`) are not supported.
- **No `perform` inside a closure**: the effect coroutine machinery is not available inside a closure body.
- **No shadowing in capture**: if a closure-body `let` reuses an outer variable's name,
  the outer name is incorrectly treated as captured. Use distinct names for closure locals.

## Closures as Arguments

Closures can be passed to functions that accept the same signature:

```frust
fn apply(f: |f32| -> f32, x: f32) -> f32 = {
    f(x)
}

let doubled: f32 = apply(|v: f32| -> f32 { v * 2.0 }, 3.0);
```

## Real Pattern: Accumulator

```frust
let mut total: f32 = 0.0;
let add_to_total: |f32| -> f32 = |x: f32| -> f32 {
    total + x
};

let sum: f32 = add_to_total(5.0);
```

Note: `total` is captured by value at the moment the closure is created.
Mutations to `total` after that point do not affect the closure.
