# Chapter 8: Interfaces and Impl Blocks

## Interface Declaration

An interface defines a named set of method signatures — a capability contract:

```frust
interface Drawable {
    fn draw(&self)
}

interface AudioProcessor {
    fn process(&mut self, input: f32) -> f32
}

interface Serializable {
    fn to_string(&self) -> String
}
```

## Impl Block (Inherent Methods)

An `impl` block adds methods to a type:

```frust
struct Counter {
    count: i64
}

impl Counter {
    fn get(&self) -> i64 = self.count
    fn increment(&mut self) = {
        self.count = self.count + 1
    }
    fn reset(&mut self) = {
        self.count = 0
    }
}
```

### Self parameter forms

| Form | Meaning |
|---|---|
| `self` | Takes ownership of the receiver |
| `&self` | Borrows the receiver (read-only) |
| `&mut self` | Mutably borrows the receiver |

### Calling methods

```frust
let mut c: Counter = Counter { count: 0 };
c.increment();
let n: i64 = c.get();
```

## Impl for Interface

To satisfy an interface contract, implement it with `impl Interface for Type`:

```frust
struct MyWidget {
    label: String
}

impl Drawable for MyWidget {
    fn draw(&self) = {
        frust_print_str(self.label)
    }
}
```

The compiler generates a vtable for the `(interface, type)` pair,
enabling interface dispatch (dynamic polymorphism).

## Generic Impl Blocks

```frust
struct Box<T> { value: T }

impl<T> Box<T> {
    fn get(self) -> T = self.value
    fn replace(&mut self, new_val: T) = {
        self.value = new_val
    }
}
```

Called on concrete instantiations:

```frust
let mut b: Box<i64> = Box { value: 10 };
let v: i64 = b.get();
b.replace(99);
```

## Interface as a Type

An interface name can be used as a type, enabling runtime polymorphism
(the compiler passes a vtable pointer alongside the data pointer):

```frust
fn render(d: Drawable) = {
    d.draw()
}
```

## Full Example

```frust
interface Shape {
    fn area(&self) -> f32
    fn perimeter(&self) -> f32
}

struct Circle { radius: f32 }
struct Rect   { width: f32, height: f32 }

impl Shape for Circle {
    fn area(&self) -> f32 = {
        self.radius * self.radius * 3.14159
    }
    fn perimeter(&self) -> f32 = {
        2.0 * 3.14159 * self.radius
    }
}

impl Shape for Rect {
    fn area(&self) -> f32 = {
        self.width * self.height
    }
    fn perimeter(&self) -> f32 = {
        2.0 * (self.width + self.height)
    }
}

fn print_area(s: Shape) = {
    frust_print_str("area: ")
    // ... print s.area()
}
```
