# Chapter 7: Enums and Match

## Enum Declaration

Enums are discriminated unions. Each variant may carry zero or more values:

```frust
enum Direction { North, South, East, West }

enum Shape {
    Circle(f32),
    Rect(f32, f32),
    Point
}

enum Token {
    Number(i64),
    Identifier(String),
    Operator(String),
    End
}
```

## Generic Enums

```frust
enum Option<T> { Some(T), None }
enum Result<T, E> { Ok(T), Err(E) }
```

## Constructing Enum Values

```frust
let dir: Direction = Direction::North;
let shape: Shape = Shape::Circle(3.14);
let opt: Option<i64> = Option::Some::<i64>(42);
let none: Option<i64> = Option::None::<i64>();
```

For generic enums, turbofish is required since Frust has no type inference:

```frust
let ok: Result<i64, String> = Result::Ok::<i64, String>(100);
let err: Result<i64, String> = Result::Err::<i64, String>("not found");
```

## Match Expression

`match` destructures an enum value. **Parentheses around the scrutinee are required**:

```frust
match (value) {
    Pattern => expr
    Pattern => expr
}
```

### Wildcard pattern

```frust
match (dir) {
    Direction::North => 0
    Direction::South => 1
    _ => -1
}
```

### Binding patterns

A single identifier in a match arm becomes a binding (captures the value):

```frust
match (opt) {
    Option::Some(v) => v
    Option::None => 0
}
```

### Multi-payload variants

```frust
match (shape) {
    Shape::Circle(r) => r * r * 3.14159
    Shape::Rect(w, h) => w * h
    Shape::Point => 0.0
}
```

### Struct patterns

```frust
match (token) {
    Token::Number(n) => n
    Token::Identifier(name) => 0
    Token::Operator(op) => 0
    Token::End => -1
}
```

### Literal patterns

```frust
match (code) {
    0 => "ok"
    1 => "warning"
    2 => "error"
    _ => "unknown"
}
```

### Boolean patterns

```frust
match (flag) {
    true => "yes"
    false => "no"
}
```

## Match as an Expression

`match` produces a value — all arms must be compatible types:

```frust
let area: f32 = match (shape) {
    Shape::Circle(r) => r * r * 3.14159
    Shape::Rect(w, h) => w * h
    Shape::Point => 0.0
};
```

## Option and Result

The standard `Option` and `Result` types:

```frust
enum Option<T> { Some(T), None }
enum Result<T, E> { Ok(T), Err(E) }
```

Pattern matching is the only way to extract the payload:

```frust
fn safe_divide(a: i64, b: i64) -> Result<i64, String> = {
    if (b == 0) {
        Result::Err::<i64, String>("division by zero")
    } else {
        Result::Ok::<i64, String>(a / b)
    }
}

let answer: i64 = match (safe_divide(10, 2)) {
    Result::Ok(v) => v
    Result::Err(msg) => -1
};
```

There is no `.unwrap()` or direct field access on an enum — only `match`.
