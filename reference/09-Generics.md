# Chapter 9: Generics

## Generic Structs

Declare type parameters after the struct name:

```frust
struct Box<T> { value: T }
struct Pair<A, B> { first: A, second: B }
struct Stack<T> { data: Vector<T>, size: i64 }
```

Construct with an explicit type annotation on the binding:

```frust
let b: Box<i64> = Box { value: 42 };
let p: Pair<String, f32> = Pair { first: "hello", second: 3.14 };
```

A generic struct used as a bare sub-expression with no enclosing typed `let` is not supported.
Always bind to a typed `let`.

## Generic Enums

```frust
enum Option<T> { Some(T), None }
enum Result<T, E> { Ok(T), Err(E) }
enum Tree<T> { Leaf(T), Node(own Tree<T>, own Tree<T>) }
```

## Generic Functions

Declare type parameters after the function name:

```frust
fn identity<T>(x: T) -> T = x
fn swap<A, B>(pair: Pair<A, B>) -> Pair<B, A> = {
    Pair { first: pair.second, second: pair.first }
}
```

**Frust has no type inference.** Generic function calls require explicit type arguments
using turbofish syntax (`::<`):

```frust
let x: i64 = identity::<i64>(10);
let y: f32 = identity::<f32>(0.5);
```

## Generic Impl Blocks

Use `impl<T> TypeName<T>` to add methods to a generic type:

```frust
impl<T> Box<T> {
    fn get(self) -> T = self.value
    fn replace(&mut self, v: T) = {
        self.value = v
    }
}
```

The `type_generic_args_opt` (the `<T>` after the type name) is for syntax parity only
— the type parameters from `impl<T>` are the real source of truth.

## Monomorphization

Frust generics are monomorphized — the compiler generates a separate
concrete instantiation for each type argument used. There is no boxing or
type erasure. `Box<i64>` and `Box<f32>` are two separate LLVM struct types.

## Nested Generics (Current Limitation)

A struct field typed `Vector<T>` inside `struct Box<T>` is not yet
substituted during monomorphization. Use concrete types in fields for now:

```frust
// Works:
struct FloatStack { data: Vector<f32>, size: i64 }

// May not work as expected yet:
struct Stack<T> { data: Vector<T>, size: i64 }
```

## Turbofish Reference

The turbofish operator `::<` is a single token. It must immediately follow the function or type name:

```frust
fn_name::<Type>(args)
fn_name::<T, U>(args)
Type::Variant::<T, E>(args)
```

This is the only way to supply explicit type arguments. There is no other generic call syntax.
