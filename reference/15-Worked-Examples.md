# Chapter 15: Worked Examples

All examples in this chapter are drawn from real, working Frust code.

---

## Example 1: Scalar Math (from frust-linalg)

A complete scalar math module demonstrating functions, conditionals, and `let` bindings:

```frust
pub fn abs_f32(x: f32) -> f32 = {
    if (x < 0.0) { -x } else { x }
}

pub fn min_f32(a: f32, b: f32) -> f32 = {
    if (a < b) { a } else { b }
}

pub fn max_f32(a: f32, b: f32) -> f32 = {
    if (a > b) { a } else { b }
}

pub fn clamp_f32(x: f32, lo: f32, hi: f32) -> f32 = {
    if (x < lo) { lo } else {
        if (x > hi) { hi } else { x }
    }
}

pub fn lerp_f32(a: f32, b: f32, t: f32) -> f32 = {
    a + (b - a) * t
}

pub fn saturate_f32(x: f32) -> f32 = {
    clamp_f32(x, 0.0, 1.0)
}

pub fn near_zero_f32(x: f32, eps: f32) -> bool = {
    abs_f32(x) <= eps
}

pub fn approx_eq_f32(a: f32, b: f32, eps: f32) -> bool = {
    abs_f32(a - b) <= eps
}

pub fn sign_f32(x: f32) -> f32 = {
    if (x < 0.0) { -1.0 } else {
        if (x > 0.0) { 1.0 } else { 0.0 }
    }
}

pub fn step_f32(edge: f32, x: f32) -> f32 = {
    if (x < edge) { 0.0 } else { 1.0 }
}

pub fn smoothstep_f32(edge0: f32, edge1: f32, x: f32) -> f32 = {
    let t: f32 = saturate_f32((x - edge0) / (edge1 - edge0));
    t * t * (3.0 - 2.0 * t)
}
```

**Patterns demonstrated:**
- `pub fn` for library exports
- `if (cond) { a } else { b }` as an expression
- Nested `if`/`else` chains
- `let` with type annotation
- Calling helper functions within a function body

---

## Example 2: 3D Vector (from frust-linalg)

Struct declaration and a set of operations:

```frust
struct Vec3f { x: f32, y: f32, z: f32 }

pub fn vec3f(x: f32, y: f32, z: f32) -> Vec3f = {
    Vec3f { x: x, y: y, z: z }
}

pub fn vec3f_zero() -> Vec3f = {
    vec3f(0.0, 0.0, 0.0)
}

pub fn vec3f_add(a: Vec3f, b: Vec3f) -> Vec3f = {
    vec3f(a.x + b.x, a.y + b.y, a.z + b.z)
}

pub fn vec3f_sub(a: Vec3f, b: Vec3f) -> Vec3f = {
    vec3f(a.x - b.x, a.y - b.y, a.z - b.z)
}

pub fn vec3f_scale(v: Vec3f, s: f32) -> Vec3f = {
    vec3f(v.x * s, v.y * s, v.z * s)
}

pub fn vec3f_dot(a: Vec3f, b: Vec3f) -> f32 = {
    a.x * b.x + a.y * b.y + a.z * b.z
}

pub fn vec3f_cross(a: Vec3f, b: Vec3f) -> Vec3f = {
    vec3f(
        a.y * b.z - a.z * b.y,
        a.z * b.x - a.x * b.z,
        a.x * b.y - a.y * b.x
    )
}

pub fn vec3f_length_sq(v: Vec3f) -> f32 = {
    vec3f_dot(v, v)
}

pub fn vec3f_length(v: Vec3f) -> f32 = {
    sqrt(vec3f_length_sq(v))
}

pub fn vec3f_normalize(v: Vec3f) -> Vec3f = {
    let len: f32 = vec3f_length(v);
    if (near_zero_f32(len, 0.000001)) { vec3f_zero() } else { vec3f_scale(v, 1.0 / len) }
}

pub fn vec3f_lerp(a: Vec3f, b: Vec3f, t: f32) -> Vec3f = {
    vec3f(
        lerp_f32(a.x, b.x, t),
        lerp_f32(a.y, b.y, t),
        lerp_f32(a.z, b.z, t)
    )
}

pub fn vec3f_reflect_unit(v: Vec3f, unit_normal: Vec3f) -> Vec3f = {
    vec3f_sub(v, vec3f_scale(unit_normal, 2.0 * vec3f_dot(v, unit_normal)))
}
```

**Patterns demonstrated:**
- Struct definition and construction
- Field access (`v.x`, `a.y`)
- Functions returning structs
- Building on helper functions (`vec3f_length_sq` calls `vec3f_dot`)
- Guard pattern: normalize checks for near-zero length before dividing

---

## Example 3: Enum with Match

A simple direction type with pattern matching:

```frust
enum Direction { North, South, East, West }

fn direction_name(d: Direction) -> String = {
    match (d) {
        Direction::North => "North"
        Direction::South => "South"
        Direction::East  => "East"
        Direction::West  => "West"
    }
}

fn opposite(d: Direction) -> Direction = {
    match (d) {
        Direction::North => Direction::South
        Direction::South => Direction::North
        Direction::East  => Direction::West
        Direction::West  => Direction::East
    }
}
```

---

## Example 4: Result for Error Handling

```frust
enum Result<T, E> { Ok(T), Err(E) }

fn safe_divide(a: i64, b: i64) -> Result<i64, String> = {
    if (b == 0) {
        Result::Err::<i64, String>("division by zero")
    } else {
        Result::Ok::<i64, String>(a / b)
    }
}

entry fn main() -> i64 = {
    let result: Result<i64, String> = safe_divide(10, 2);
    let value: i64 = match (result) {
        Result::Ok(v) => v
        Result::Err(msg) => -1
    };
    value
}
```

---

## Example 5: Generic Box

```frust
struct Box<T> { value: T }

impl<T> Box<T> {
    fn get(self) -> T = self.value
    fn replace(&mut self, v: T) = {
        self.value = v
    }
}

entry fn main() -> i64 = {
    let mut b: Box<i64> = Box { value: 10 };
    let first: i64 = b.get();   // 10
    b.replace(42);
    0
}
```

---

## Example 6: Growable List

```frust
entry fn main() -> i64 = {
    let mut scores: Vector<i64> = Vector::new();
    scores.push(100);
    scores.push(200);
    scores.push(150);

    let mut total: i64 = 0;
    for i in 0..scores.len() {
        total = total + scores[i]
    };

    // total == 450
    0
}
```

---

## Example 7: Fixed-Size Audio Buffer

```frust
fn apply_gain(buf: Array<f32, 512>, gain: f32) -> Array<f32, 512> = {
    let mut out: Array<f32, 512> = Array::new();
    for i in 0..512 {
        out[i] = buf[i] * gain
    };
    out
}
```

---

## Example 8: Closure Capture

```frust
fn make_adder(base: i64) -> |i64| -> i64 = {
    |x: i64| -> i64 { x + base }
}

entry fn main() -> i64 = {
    let add10: |i64| -> i64 = make_adder(10);
    let result: i64 = add10(5);   // 15
    0
}
```
