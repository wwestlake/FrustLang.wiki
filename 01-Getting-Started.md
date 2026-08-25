# Getting Started

Frust is a compiled language built on LLVM. This page gets you from "nothing installed" to your first running Frust program.

> **Using a release ZIP?** Download and extract the latest build from the [Releases](https://github.com/wwestlake/FrustLang/releases) page. You do not need LLVM to run the compiler, `frate`, or the IDE. LLVM is only needed when building Frust itself from source.

## Building the compiler

### 1. Prerequisites

You'll need LLVM (via vcpkg), CMake, a Visual Studio 2022 toolchain, and WinFlexBison installed first. See the main [README](https://github.com/wwestlake/FrustLang)'s Building section for the full list — this page assumes those are already in place.

### 2. Clone the repository

`06_frust_library` (the standard library) is a git submodule, so clone with `--recurse-submodules` — a plain clone leaves that directory empty and later steps will fail:

```
git clone --recurse-submodules https://github.com/wwestlake/FrustLang.git
```

(Already have a plain clone with no submodule content? Run `git submodule update --init` inside it instead of re-cloning.)

### 3. Navigate to Frust core

Everything in this section happens inside the core compiler's own directory — not the repo root:

```
cd FrustLang\projects\01_language_paradigms\02_functional
```

This is the directory that actually contains the CMake preset for the compiler itself; other subprojects (the IDE, etc.) have their own separate build directories elsewhere in `projects\`, covered later in this tutorial.

### 4. Configure

Still inside `projects\01_language_paradigms\02_functional`:

```
cmake --preset windows-vcpkg
```

This creates a `build\` subdirectory right there (`projects\01_language_paradigms\02_functional\build\`) and configures it — the preset is what supplies the LLVM/WinFlexBison paths for this machine's toolchain, so use it rather than a bare `cmake ..` (which won't find LLVM on its own).

### 5. Build

Same directory:

```
cmake --build build --config Debug
```

This compiles `frust_compiler` (and `frate`, pulled in alongside it). When it finishes, the actual executables don't stay in that local `build\` folder — they land in the **repository's top-level** `bin\Debug\` directory: `FrustLang\bin\Debug\frust_compiler.exe`.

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
