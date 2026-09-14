# Chapter 6: Structs

## Declaration

```frust
struct Name {
    field: Type,
    field: Type
}
```

```frust
struct Vec3f {
    x: f32,
    y: f32,
    z: f32
}

struct Player {
    health: i64,
    position: Vec3f,
    name: String
}
```

## Construction

Fields are named at construction time:

```frust
let v: Vec3f = Vec3f { x: 1.0, y: 0.0, z: 0.0 };
let p: Player = Player { health: 100, position: v, name: "Alice" };
```

## Field Access

```frust
let x: f32 = v.x;
let hp: i64 = p.health;
```

## Field Mutation

With a `mut` binding:

```frust
let mut v: Vec3f = Vec3f { x: 0.0, y: 0.0, z: 0.0 };
v.x = 1.0;
v.y = 2.0;
```

## Structs as Function Arguments and Return Values

Structs are passed and returned by value (heap-allocated internally):

```frust
pub fn vec3f(x: f32, y: f32, z: f32) -> Vec3f = {
    Vec3f { x: x, y: y, z: z }
}

pub fn vec3f_add(a: Vec3f, b: Vec3f) -> Vec3f = {
    vec3f(a.x + b.x, a.y + b.y, a.z + b.z)
}
```

## Generic Structs

```frust
struct Box<T> {
    value: T
}

struct Pair<A, B> {
    first: A,
    second: B
}
```

Constructed with explicit type on the binding (the constructor call has no way to infer the type):

```frust
let b: Box<i64> = Box { value: 42 };
let pair: Pair<i64, f32> = Pair { first: 10, second: 3.14 };
```

## Nested Structs

```frust
struct AABB {
    min: Vec3f,
    max: Vec3f
}

let bounds: AABB = AABB {
    min: vec3f(-1.0, -1.0, -1.0),
    max: vec3f( 1.0,  1.0,  1.0)
};

let width: f32 = bounds.max.x - bounds.min.x;
```

## Real Examples (from frust-linalg)

```frust
struct Vec2f { x: f32, y: f32 }
struct Vec3f { x: f32, y: f32, z: f32 }
struct Vec4f { x: f32, y: f32, z: f32, w: f32 }

pub fn vec3f_hadamard(a: Vec3f, b: Vec3f) -> Vec3f = {
    vec3f(a.x * b.x, a.y * b.y, a.z * b.z)
}

pub fn vec3f_project_onto_unit(v: Vec3f, unit_axis: Vec3f) -> Vec3f = {
    vec3f_scale(unit_axis, vec3f_dot(v, unit_axis))
}

pub fn vec3f_reflect_unit(v: Vec3f, unit_normal: Vec3f) -> Vec3f = {
    vec3f_sub(v, vec3f_scale(unit_normal, 2.0 * vec3f_dot(v, unit_normal)))
}
```
