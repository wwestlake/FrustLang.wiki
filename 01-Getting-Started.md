# Getting Started

Frust is a compiled language built on LLVM. This page gets you from "nothing installed" to your first running Frust program.

## Building the compiler

Frust doesn't ship prebuilt binaries yet — you build `frust_compiler` from source. From `projects/01_language_paradigms/02_functional`:

```
cmake --preset windows-vcpkg
cmake --build build --config Debug
```

This produces `frust_compiler.exe` under the repo's top-level `bin/Debug/` directory. See the main [README](https://github.com/wwestlake/FrustLang) for the full list of required tools (LLVM, CMake, a Visual Studio 2022 toolchain, WinFlexBison).

## Your first program

Create a file called `hello.frust`:

```frust
extern fn frust_print_str(val: String);

entry fn main() -> i64 = {
    frust_print_str("Hello, Frust!\n");
    0
}
```

A few things worth noticing already, since they're true of every Frust program:

- **`extern fn`** declares a function that exists outside this file — here, a C-level runtime helper the compiler itself provides for printing (`frust_print_str`). You'll see `extern fn` again anywhere Frust code needs to call into the operating system or a host application.
- **`entry`** marks which function the program actually starts running from. A file needs exactly one `entry`-marked function (or, if none is marked, a plain function literally named `main` is used instead).
- **Function bodies use `=` before the block**, not just a bare `{ }`: `fn main() -> i64 = { ... }`. This shows up on every function you'll write.
- **The last expression in a block is its value** — there's no `return 0;` needed at the end; the block's final expression (`0`) is what gets returned. `main`'s return type is `i64` because that's the process exit code.

## Running it

There's no separate "compile then run" step yet for quick scripts — `frust_compiler` runs a file directly, JIT-compiling it on the spot:

```
frust_compiler.exe hello.frust
```

(Run it from wherever `frust_compiler.exe` actually lives for you — `bin\Debug\` or `bin\Release\` if you built from source, or wherever you extracted it if you're using a downloaded release build.)

You should see the program's own output (`Hello, Frust!`) followed by the compiler's own debug trace (an AST dump and a final exit-code line) — that surrounding output comes from the compiler itself, not your program; only the `Hello, Frust!` line is what your code actually printed.

## What's next

The rest of this tutorial builds up the language piece by piece: [Variables and Types](02-Variables-and-Types), then functions, structs, control flow, and on through Frust's more distinctive features (real generics, `own`/`shared` memory management, interfaces, and live metaprogramming).
