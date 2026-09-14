# Chapter 10: Smart Pointers

## Overview

Frust has four smart pointer qualifiers: `own`, `shared`, `weak`, and `raw`.
They appear in both type annotations and construction expressions.

| Qualifier | Semantics |
|---|---|
| `own T` | Sole owner. Freed when the binding goes out of scope. |
| `shared T` | Reference-counted. Safe to have multiple owners. |
| `weak T` | Non-owning reference to a `shared T`. Must be upgraded before use. |
| `raw* T` | Raw unsafe pointer. No automatic lifetime management. |

## Own

`own` gives sole ownership of a heap-allocated struct:

```frust
let node: own TreeNode = own TreeNode { value: 42, left: ... };
```

Type annotation:
```frust
let p: own Point = own Point { x: 1.0, y: 2.0 };
```

The value is freed when `p` goes out of scope, provided it has not been moved
(passed as an argument, or rebound). Move tracking is conservative — any use
inside a nested control-flow construct disables automatic drop.

## Shared

`shared` gives reference-counted heap allocation:

```frust
let counter: shared Counter = shared Counter { count: 0 };
```

Assigning a `shared` value to another binding retains the reference count.
When the last binding drops, the object is freed.

```frust
let a: shared Counter = shared Counter { count: 0 };
let b: shared Counter = a;   // both a and b point to the same Counter
```

## Weak

`weak` is a non-owning reference. It does not keep the object alive:

```frust
let w: weak Counter = weak counter_ref;
```

Upgrade a `weak` to `shared` before use:

```frust
// upgrade() returns Option<shared T>
let maybe: Option<shared Counter> = w.upgrade();
match (maybe) {
    Option::Some(c) => c.get()
    Option::None => 0
}
```

## Raw Pointers

`raw* T` is an unsafe raw pointer. Arithmetic and dereference are both supported:

```frust
extern fn malloc(size: usize) -> raw* i64;
extern fn free(ptr: raw* i64);

let buf: raw* i64 = malloc(8);
*buf = 42;
let value: i64 = *buf;
free(buf);
```

Pointer arithmetic:

```frust
let next: raw* i64 = buf + 1;   // one element stride forward
let prev: raw* i64 = buf - 1;
```

Dereference of a compound expression requires an intermediate binding:

```frust
// This works:
let p2: raw* i64 = buf + 2;
let v: i64 = *p2;

// This does NOT work (no inline deref of arithmetic expression):
// let v: i64 = *(buf + 2);
```

## Smart Pointer Construction Syntax

The qualifier (`own`, `shared`, `raw`, `weak`) precedes the struct literal
or expression:

```frust
own StructName { field: value }
shared StructName { field: value }
raw StructName { field: value }
weak existing_binding
```

## Type Annotation Syntax

```frust
let p: own MyStruct = ...;
let s: shared MyStruct = ...;
let w: weak MyStruct = ...;
let r: raw* MyStruct = ...;
let ref_p: &MyStruct = ...;
```
