# Chapter 11: Collections

## Vector<T> — Growable Array

`Vector<T>` is a heap-backed growable array. It is a compiler intrinsic, not a user-defined type.

### Construction

The type annotation on the `let` binding is required — the constructor has no other way to know `T`:

```frust
let mut v: Vector<i64> = Vector::new();
let mut words: Vector<String> = Vector::new();
let mut points: Vector<f32> = Vector::new();
```

### Push

```frust
v.push(10);
v.push(20);
v.push(30);
```

Growth is amortized (doubles capacity from a base of 4).

### Length

```frust
let count: i64 = v.len();
```

### Get by index

```frust
let first: i64 = v.get(0);
let last: i64 = v.get(v.len() - 1);
```

### Bracket read and write

```frust
let x: i64 = v[2];
v[2] = 99;
```

Bracket writes include a bounds check that panics on out-of-range access.
Bracket reads do **not** currently bounds-check — keep indices in range.

### Iteration with for

```frust
for i in 0..v.len() {
    let item: i64 = v[i];
    // use item
}
```

---

## Array<T, N> — Fixed-Capacity Array

`Array<T, N>` is a fixed-size, real-time-safe heap array. Size `N` is a compile-time constant.
No push, no realloc — ever.

`Array<N>` is sugar for `Array<i64, N>`.

### Construction

Zero-filled on creation:

```frust
let buf: Array<f32, 256> = Array::new();
let counters: Array<i64, 8> = Array::new();
let samples: Array<128> = Array::new();   // Array<i64, 128>
```

### Read and Write

Both bracket read and write are bounds-checked:

```frust
buf[0] = 1.0;
buf[255] = 0.5;
let v: f32 = buf[128];
```

Out-of-range access panics with a clear message, on both read and write.

### Use Case: Audio DSP

```frust
fn process_buffer(buf: Array<f32, 512>, gain: f32) -> Array<f32, 512> = {
    let mut out: Array<f32, 512> = Array::new();
    for i in 0..512 {
        out[i] = buf[i] * gain
    };
    out
}
```

---

## Vec<N> — Fixed-Size Float Vector (Math)

`Vec<N>` is a compile-time-fixed-size LLVM vector of floats — for SIMD-style linear algebra, not general storage.
It supports dot product, length, and normalize as builtins. It is distinct from `Vector<T>`.

```frust
let v: Vec<3> = [1.0, 0.0, 0.0];
```

---

## Array Literal

`[e1, e2, e3]` constructs a `Vec<N>` (fixed-size float vector):

```frust
let rgb: Vec<3> = [1.0, 0.0, 0.0];
let quat: Vec<4> = [0.0, 0.0, 0.0, 1.0];
```
