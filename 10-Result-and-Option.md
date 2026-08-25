# Result and Option

`Result<T, E>` and `Option<T>` are Frust's structured alternative to the "return -1/null/0 and hope the caller knows the convention" pattern — and unlike `Vector<T>`, they aren't a compiler built-in. They're real Frust code, built entirely on top of generics (see [Generics](08-Generics)), living in the standard library at `core/src/result.fr`/`option.fr`.

```frust
struct Result<T, E> {
    is_ok: bool,
    ok_value: T,
    err_value: E
}

fn Result::ok<T, E>(v: T) -> Result<T, E> = {
    let r: Result<T, E> = Result { is_ok: true, ok_value: v };
    r
}

fn Result::err<T, E>(e: E) -> Result<T, E> = {
    let r: Result<T, E> = Result { is_ok: false, err_value: e };
    r
}
```

A function name can be a **qualified path** (`Result::ok`, not just a bare identifier) — that's what gives you the `Result::ok(...)` call-site look of a "constructor," even though it's really just an ordinary generic free function.

## Using it

```frust
fn safe_divide(a: i64, b: i64) -> Result<i64, String> = {
    if (b == 0) {
        Result::err::<i64, String>("division by zero")
    } else {
        Result::ok::<i64, String>(a / b)
    }
}

fn main() -> i64 = {
    let r: Result<i64, String> = safe_divide(10, 0);
    if (r.is_ok) {
        r.ok_value
    } else {
        -1
    }
}
```

Always check `is_ok` before reading `ok_value`/`err_value` — there's no enforced safety against reading the wrong one yet (that's what real pattern matching would eventually give you; it isn't built yet).

## One easy-to-hit rule: bind a generic struct literal through a typed `let` first

Notice `Result::ok`'s body doesn't just write `Result { is_ok: true, ok_value: v }` as its final expression — it binds it to `let r: Result<T, E> = ...` first, then returns `r`. This isn't stylistic: a generic struct literal used as a bare expression with no enclosing typed `let` doesn't have anywhere to get its concrete type arguments from yet, and fails to compile. Whenever you construct a generic struct inside a generic function, give it an explicit typed `let` first — same rule applies to `Option::some`/`Option::none` in `option.fr`.

## `Option<T>`

Same shape, one type parameter:

```frust
struct Option<T> { has_value: bool, value: T }

let o: Option<i64> = Option::some::<i64>(99);
let n: Option<i64> = Option::none::<i64>();
```

In normal use you won't write any of the struct/constructor definitions above yourself — they already exist in `core`. See [Standard Library](13-Standard-Library).

## Next

[Closures](11-Closures)
