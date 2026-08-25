# Interfaces

Frust has real interfaces with real, compiler-enforced conformance and genuine runtime dynamic dispatch — not duck typing.

## Declaring an interface

```frust
interface Shape {
    fn area(self) -> i64
}
```

Note there's no `;` and no body — an interface method signature is just its name, parameters, and return type. `self` is always the first parameter, with no type annotation of its own.

## Implementing it

```frust
struct Point { x: i64, y: i64 }

impl Shape for Point {
    fn area(self) -> i64 = { self.x * self.y }
}
```

`impl` methods DO use the `=` body syntax you've already seen on free functions.

## Dispatching through the interface

A function that takes a value typed as the interface (not the concrete struct) dispatches to whichever implementation was actually passed in, at runtime:

```frust
fn describe(s: Shape) -> i64 = { s.area() }

fn main() -> i64 = {
    let p: Point = Point { x: 3, y: 4 };
    let a: i64 = describe(p);  // 12
    0
}
```

This is real dynamic dispatch — under the hood, `s` is a fat pointer (a pointer to the data plus a pointer to a vtable), and `s.area()` looks up `area` in that vtable at runtime rather than being resolved at compile time. If `Point` had more than one `Shape`-implementing sibling type, `describe` would correctly call whichever one was actually passed, with zero changes to `describe` itself.

## Next

[Generics](08-Generics)
