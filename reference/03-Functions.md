# Chapter 3: Functions

## Basic Function Declaration

Functions are declared with `fn`. The body is a single expression — almost always a block.

```frust
fn add(a: i64, b: i64) -> i64 = {
    a + b
}
```

The return value is the final expression in the block (no `return` keyword needed unless returning early).

## No Parameters, No Return

A function with no return type returns nothing (implicitly unit):

```frust
fn greet() = {
    frust_print_str("Hello!\n")
}
```

## Early Return

```frust
fn safe_divide(a: i64, b: i64) -> i64 = {
    if (b == 0) {
        return 0
    };
    a / b
}
```

## Multiple Parameters

```frust
fn lerp_f32(a: f32, b: f32, t: f32) -> f32 = {
    a + (b - a) * t
}
```

## Qualifier Keywords

| Keyword | Meaning |
|---|---|
| `pub` | Publicly visible from other pods |
| `extern` | Declares an externally-linked function (no body) |
| `entry` | Marks the program entry point |
| `unsafe` | Marks a function as unsafe |

```frust
pub fn vec3f_add(a: Vec3f, b: Vec3f) -> Vec3f = {
    vec3f(a.x + b.x, a.y + b.y, a.z + b.z)
}

extern fn malloc(size: usize) -> raw* i64;
extern fn free(ptr: raw* i64);

entry fn main() -> i64 = {
    0
}
```

## Prototype (Signature Only)

A function can be declared without a body using `;` instead of `= expr`.
Useful for forward declarations or extern signatures:

```frust
extern fn sin(x: f64) -> f64;
extern fn cos(x: f64) -> f64;
extern fn sqrt(x: f64) -> f64;
```

## Generic Functions

Generic type parameters are declared with `<T>`:

```frust
fn identity<T>(x: T) -> T = x
```

Called with explicit type arguments (turbofish syntax — Frust has no type inference):

```frust
let result: i64 = identity::<i64>(42);
let ratio: f32 = identity::<f32>(0.5);
```

## Qualified Names

Function names can include a namespace path:

```frust
fn Result::Ok<T, E>(v: T) -> Result<T, E> = ...
fn Option::Some<T>(v: T) -> Option<T> = ...
```

Called as:

```frust
let r: Result<i64, String> = Result::Ok::<i64, String>(42);
```

## Real Examples (from frust-linalg)

```frust
pub fn abs_f32(x: f32) -> f32 = {
    if (x < 0.0) { -x } else { x }
}

pub fn clamp_f32(x: f32, lo: f32, hi: f32) -> f32 = {
    if (x < lo) { lo } else {
        if (x > hi) { hi } else { x }
    }
}

pub fn smoothstep_f32(edge0: f32, edge1: f32, x: f32) -> f32 = {
    let t: f32 = saturate_f32((x - edge0) / (edge1 - edge0));
    t * t * (3.0 - 2.0 * t)
}

pub fn vec3f_cross(a: Vec3f, b: Vec3f) -> Vec3f = {
    vec3f(
        a.y * b.z - a.z * b.y,
        a.z * b.x - a.x * b.z,
        a.x * b.y - a.y * b.x
    )
}

pub fn vec3f_normalize(v: Vec3f) -> Vec3f = {
    let len: f32 = vec3f_length(v);
    if (near_zero_f32(len, 0.000001)) { vec3f_zero() } else { vec3f_scale(v, 1.0 / len) }
}
```
