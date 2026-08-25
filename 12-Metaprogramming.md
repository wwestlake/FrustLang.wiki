# Live Metaprogramming

This is the feature that tends to surprise people. `build_time`/`quote`/`unquote` let a running Frust program build a real AST from live data, hand it to the compiler's own JIT, and get back a callable function — all while the program is already executing, not as a separate build-time-only step.

```frust
extern fn frust_jit_eval_f32(ast: ASTExpr, x: f32) -> f32;

fn build_line_eval(m: f32, b: f32) -> ASTExpr = build_time {
    quote {
        (unquote(m) * x) + unquote(b)
    }
}

fn main() -> i64 = {
    let ast: ASTExpr = build_line_eval(2.0, 1.0);   // builds y = 2x + 1, specialized right now
    let y: f32 = frust_jit_eval_f32(ast, 5.0);      // JIT-compiles and runs it: 11.0
    0
}
```

## How to read this

- **`build_time { ... }`** is mostly a marker — the block underneath it just compiles and runs as ordinary code, once, whenever `build_line_eval` is called.
- **`quote { ... }`** is the special part: instead of computing a value, it builds an actual `ASTExpr` — a real syntax-tree node, constructed at runtime — representing the expression written inside it.
- **`unquote(expr)`** inside a `quote` block compiles `expr` normally (as regular Frust code, right now, using whatever's live in scope) and splices its *runtime value* into the tree as a literal. So `unquote(m)` doesn't mean "the AST node for the parameter `m`" — it means "whatever `m`'s actual value is at this call," baked directly into the generated tree as a constant.
- **`x`** inside the `quote` block, by contrast, is *not* unquoted — it stays as a genuine free variable in the generated AST, meaning the tree still has one open parameter. That's what `frust_jit_eval_f32(ast, x)` is for: it JIT-compiles the tree into a real function taking one `f32` argument and calls it with the `x` you pass in.

This is why the example is a straight line, not a fixed number: `build_line_eval(2.0, 1.0)` bakes in a *specific* slope and intercept from whatever values it's called with, but hands back something still genuinely callable with a fresh `x` every time — a specialized function, generated on the spot.

## Why this works

A running `.frust` program shares a process with the exact compiler that built it — `frust_compiler`, the IDE's REPL, and `frust_plugin_host` all JIT and run code in-process already. "Generate code from live data and compile it in right now" is just calling back into that same pipeline from inside a running program, not a second execution model bolted on.

## Scope

`quote` currently supports literals, a free identifier (a parameter reference, like `x` above), binary/unary operators, and `unquote` — anything else inside a `quote` block is a clear compile error, not silent misbehavior.

## Next

You've now covered the whole core language. From here: [Standard Library](13-Standard-Library) covers what `core` actually gives you to build with, and the [IDE](14-IDE-Overview) pages cover Frust's development environment.
