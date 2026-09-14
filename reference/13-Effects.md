# Chapter 13: Effects

Effects are Frust's mechanism for structured algebraic side effects —
a way to name and handle operations that cross function boundaries without
throwing exceptions or returning error codes.

## Declaring an Effect

```frust
effect Log(message: String)
effect Yield(value: i64) -> i64
effect Abort(code: i64)
```

The return type (after `->`) is the value that `resume` delivers back to the performer.
If omitted, `resume` delivers nothing.

## Performing an Effect

Inside any function, `perform` triggers the nearest enclosing handler:

```frust
perform Log("starting computation")
let next: i64 = perform Yield(current_value)
```

The return value of `perform Yield(v)` is whatever value the handler passes to `resume`.

## Handling Effects

`handle expr with { effect Name(params) => handler_body }`:

```frust
handle computation() with {
    effect Log(msg) => {
        frust_print_str(msg);
        resume(0)
    }
    effect Abort(code) => {
        // don't resume — the computation stops here
        code
    }
}
```

`resume(value)` continues the computation from where `perform` was called,
delivering `value` as the result of the `perform` expression.

## Full Example

```frust
effect Ask(prompt: String) -> String
effect Tell(message: String)

fn greet() -> String = {
    let name: String = perform Ask("What is your name? ");
    perform Tell("Hello, ");
    perform Tell(name);
    name
}

handle greet() with {
    effect Ask(prompt) => {
        frust_print_str(prompt);
        resume("World")
    }
    effect Tell(msg) => {
        frust_print_str(msg);
        resume("")
    }
}
```

## Constraints

- `perform` inside a closure body is not supported.
- Effects work through the coroutine/trampoline mechanism in the compiler.
  Not every function body shape has been tested with effects.
