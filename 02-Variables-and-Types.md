# Variables and Types

## Declaring a variable

Every variable is declared with `let`, and every `let` needs a type annotation:

```frust
let a: i64 = 10;
let b: f64 = 3.5;
let c: bool = true;
let d: String = "hi";
```

Frust's primitive types: `i64`/`i32` (signed integers), `f64`/`f32` (floating point), `bool`, and `String` (a null-terminated pointer — Frust has no separate string-slice type yet, `String` is what you use everywhere).

## Mutability is explicit and enforced

By default, a `let` binding is immutable — trying to assign to it a second time is a real compile error, not just a style convention:

```
frust: codegen error: cannot assign to immutable or unknown variable 'a'
```

To allow reassignment, mark the binding `mut`:

```frust
let mut counter: i64 = 0;
counter = counter + 1;
counter = counter + 1;
// counter is now 2
```

## Printing values

There's no `print(x)` that works on anything yet — each primitive type has its own formatting function, and printing itself goes through `frust_print_str`:

```frust
extern fn frust_print_str(val: String);
extern fn frust_format_i64(val: i64) -> String;

entry fn main() -> i64 = {
    let a: i64 = 10;
    frust_print_str(frust_format_i64(a));
    frust_print_str("\n");
    0
}
```

`frust_format_i64`/`frust_format_f64`/`frust_format_bool` all convert a value to a `String` you can then pass to `frust_print_str`. (Once you're building against the standard library rather than a single standalone file, `core`'s `console_io` module wraps these as `format_i64`/`println_str`/etc. — see the [Standard Library](13-Standard-Library) page.)

## Next

[Functions](03-Functions)
