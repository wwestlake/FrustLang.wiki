# Chapter 5: Expressions and Control Flow

Frust is expression-oriented. Every control flow construct is an expression
that produces a value.

## Blocks

A block `{ ... }` contains semicolon-separated statements and an optional trailing expression:

```frust
let result: i64 = {
    let a: i64 = 3;
    let b: i64 = 4;
    a * a + b * b     // value of the block: 25
};
```

## If / Else

```frust
if condition { expr }

if condition { expr } else { expr }

if condition { expr } else if other_condition { expr } else { expr }
```

`if` is an expression — both branches must produce compatible types when used as a value:

```frust
let abs_x: f32 = if (x < 0.0) { -x } else { x };
```

**Important**: The condition cannot be a bare identifier immediately followed by `{`.
Use a comparison or wrap in parentheses:

```frust
// Works
if (x > 0) { ... }
if (flag == true) { ... }

// Does NOT parse — use a comparison instead
// if flag { ... }
```

## While

```frust
while condition {
    // body
}
```

```frust
let mut i: i64 = 0;
while i < 10 {
    i = i + 1
};
```

## Loop

`loop` runs forever until `break`:

```frust
loop {
    if (done == true) {
        break
    };
    // continue working
}
```

## For

Range-based iteration over integer bounds:

```frust
for i in 0..10 {
    // i goes 0, 1, 2, ..., 9
}
```

Both bounds are expressions. The range is exclusive of the upper bound.

```frust
for idx in start..end {
    let val: i64 = buf[idx];
    // ...
}
```

## Break and Continue

```frust
break       // exits the nearest enclosing loop
continue    // skips to the next iteration
```

## Match

`match` requires **parentheses** around the scrutinee:

```frust
match (expr) {
    Pattern => result_expr
    Pattern => result_expr
}
```

No commas between arms. Arms are separated by whitespace.

```frust
let description: String = match (shape) {
    Shape::Circle(r) => "a circle"
    Shape::Rect(w, h) => "a rectangle"
    Shape::Point => "a point"
};
```

See [Chapter 7: Enums and Match](./07-Enums-and-Match.md) for full pattern syntax.

## Arithmetic and Bitwise Operators

```frust
a + b      // add
a - b      // subtract
a * b      // multiply
a / b      // divide
a % b      // remainder

a & b      // bitwise AND
a | b      // bitwise OR
a ^ b      // bitwise XOR
a << n     // left shift
a >> n     // right shift

-a         // negate
!a         // logical / bitwise NOT
```

## Comparison

```frust
a == b     // equal
a != b     // not equal
a < b      // less than
a > b      // greater than
a <= b     // less than or equal
a >= b     // greater than or equal
```

## Type Cast

```frust
expr as TargetType
```

```frust
let n: i64 = 42;
let f: f64 = n as f64;
```

## Member Access and Calls

```frust
v.x             // field access
v.method(args)  // method call
f(a, b, c)      // function call
a[i]            // index
```

## Path Expressions

```frust
SomeName            // single identifier
Module::Name        // qualified path
Enum::Variant       // enum variant constructor
```

## Parenthesized Expressions

```frust
(a + b) * c
```

## Real Examples

```frust
pub fn sign_f32(x: f32) -> f32 = {
    if (x < 0.0) { -1.0 } else {
        if (x > 0.0) { 1.0 } else { 0.0 }
    }
}

pub fn step_f32(edge: f32, x: f32) -> f32 = {
    if (x < edge) { 0.0 } else { 1.0 }
}

pub fn near_zero_f32(x: f32, eps: f32) -> bool = {
    abs_f32(x) <= eps
}
```
