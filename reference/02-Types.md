# Chapter 2: Types

## Primitive Types

| Type | Description |
|---|---|
| `i32` | 32-bit signed integer |
| `i64` | 64-bit signed integer |
| `usize` | Pointer-sized unsigned integer |
| `f32` | 32-bit float |
| `f64` | 64-bit float |
| `bool` | Boolean |
| `String` | String (or `string`) |

## Type Annotations

Type annotations use `:`:

```frust
let x: i64 = 42;
let name: String = "hello";
let ratio: f32 = 0.5;
```

## Struct Types

Structs are user-defined named types with named fields:

```frust
struct Vec3f {
    x: f32,
    y: f32,
    z: f32
}
```

Access fields with `.`:

```frust
let v: Vec3f = Vec3f { x: 1.0, y: 2.0, z: 3.0 };
let len_x: f32 = v.x;
```

## Enum Types

Enums are discriminated unions. Each variant may carry data:

```frust
enum Direction { North, South, East, West }

enum Shape {
    Circle(f32),
    Rect(f32, f32),
    Point
}

enum Result<T, E> { Ok(T), Err(E) }
enum Option<T> { Some(T), None }
```

## Generic Types

Type parameters are declared with `<T>` or `<T, U>`:

```frust
struct Box<T> { value: T }
struct Pair<A, B> { first: A, second: B }
```

Instantiated with concrete types:

```frust
let b: Box<i64> = Box { value: 42 };
```

## Smart Pointer Types

| Type form | Meaning |
|---|---|
| `own T` | Sole owner, freed when it goes out of scope |
| `shared T` | Reference counted, cloned by retain |
| `weak T` | Weak reference to a `shared T`, must be upgraded |
| `&T` | Reference |
| `raw* T` | Unsafe raw pointer |

```frust
let p: own MyStruct = own MyStruct { field: 1 };
let s: shared Counter = shared Counter { count: 0 };
```

## Array and Vector Types

| Type | Description |
|---|---|
| `Vector<T>` | Growable heap array |
| `Array<N>` | Fixed-size array of `i64`, size N |
| `Array<T, N>` | Fixed-size array of type T, size N |
| `Vec<N>` | Fixed-size float vector for math (LLVM vector type) |

```frust
let mut v: Vector<i64> = Vector::new();
let buf: Array<f32, 256> = Array::new();
```

## Refinement Types

Types can carry numeric constraints:

```frust
// Range refinement
type Probability = f32[0.0..1.0]

// Comparison refinement
type PositiveF32 = f32[>= 0.0]
type NonZeroI64 = i64[!= 0]
```

## Raw Pointer Type

```frust
let ptr: raw* i64 = ...;
let value: i64 = *ptr;
*ptr = 99;
```

Pointer arithmetic:

```frust
let next: raw* i64 = ptr + 1;
let prev: raw* i64 = ptr - 1;
```

## Type Aliases

```frust
type Meters = f64
type Index = usize
type PlayerHealth = i64[0..100]
```
