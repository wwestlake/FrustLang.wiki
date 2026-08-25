# Generics

Frust's generics are real monomorphization — each concrete type you use a generic function or struct with gets its own separately compiled version, the same strategy Rust and C++ use. There's no boxing, no type erasure, and no shared "generic" machine code doing runtime type dispatch.

## Generic structs

```frust
struct Box<T> { value: T }
```

## Generic functions and the turbofish

```frust
fn identity<T>(x: T) -> T = { x }

fn main() -> i64 = {
    let a: i64 = identity::<i64>(42);
    let b: f32 = identity::<f32>(3.14);
    0
}
```

Frust has no type inference, so a generic call always needs its concrete type argument spelled out explicitly with `::<T>` — this is called "turbofish" syntax (borrowed from Rust, where the same ambiguity between `<` as "less than" and `<` as "start of a type argument list" exists). You can't just write `identity(42)` and let the compiler figure out `T`.

## Known current limits

Generic **methods** on an `impl` block (`impl<T> Box<T> { fn get(self) -> T }`) aren't supported yet — only generic free functions and generic structs are. And a generic function's own body can't call *another* explicit-generic-arg function — that's a real, named limitation, not silent misbehavior (it's a clear compile error if you try). See [LANGUAGE_GAPS.md](https://github.com/wwestlake/FrustLang/blob/master/projects/01_language_paradigms/02_functional/LANGUAGE_GAPS.md) #4 for the current, exact state.

## Next

[Collections](09-Collections)
