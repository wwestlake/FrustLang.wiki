# Standard Library

Every example so far in this tutorial has been a single standalone `.frust` file, declaring its own `extern fn`s directly. In real projects, you'll build against `core` — Frust's standard library pod — instead of re-declaring things like `malloc` or string formatting yourself.

## What's in `core`

`core`'s file list lives in one place, `core/src/lib.fr`, and it's worth knowing this file is authoritative in a very literal sense: **it's what `frate` actually reads to decide which files are part of the build — not a directory scan.** A `.fr` file sitting in `core/src/` that isn't listed there simply isn't compiled in, on purpose.

As of this writing, `core` includes:

- **`console_io`** — string formatting (`format_i64`/`format_f64`/`format_bool`) and output (`println_str` and friends) — the friendly wrapper around the raw `frust_print_str`/`frust_format_*` externs you've been using directly throughout this tutorial.
- **`string`** — the 64-bit-safe parts of libc's `string.h`.
- **`mem`** — `malloc`/`free`/`realloc`/`memcpy`/`memset`/`memmove`.
- **`math`** — `abs`/`min`/`max`/`clamp`, trig, and other `libm` functions.
- **`option`** / **`result`** — `Option<T>`/`Result<T, E>`, exactly as shown in [Result and Option](10-Result-and-Option).
- **`file_io`** — `fopen`/`fread`/`fwrite`/`fgets`.
- **`time`** / **`random`** — `clock()`, and a dependency-free PRNG seeded from it.
- **`process`** — `exit`/`abort`/`getenv`, `panic`/`assert`.
- **`buffer`** — indexed raw pointer read/write.
- **`mutex`** / **`thread`** — Win32 synchronization and thread creation wrappers.
- **`task`** / **`curry`** / **`promise`** / **`combinators`** — a small async/task-monad layer (`run`/`then`, partial application, `resolve`, `all2`/`race2`).
- **`procspawn`** / **`process_task`** — real OS-process-level multiprocessing (spawn a second `frust_compiler` process, communicate via files and environment variables).
- **`events`** / **`services`** — the event-subscription and plugin-to-plugin service-discovery system used by [the IDE's plugin host](15-IDE-Plugin-System).

`automation.fr` (the `Automation` interface plus reference implementations) is deliberately **not** part of `core` — it carries its own embedded plugin manifest, and pulling it into a shared pod would guarantee a manifest conflict for any plugin also declaring its own. Load it standalone instead.

## Building a real, multi-file project

Single-file examples run directly through `frust_compiler.exe`, as you've been doing throughout this tutorial. A real project — one with more than one file, and one that depends on `core` — is built with **`frate`**, Frust's build tool, instead:

```
frate build
frate run
```

run from your project's root. `frate` resolves declared dependencies (including `core`), compiles your pod's entry file, and links the result. See the [FRATE_SPEC.md](https://github.com/wwestlake/FrustLang/blob/master/projects/05_frate/FRATE_SPEC.md) for the full manifest format and workspace/dependency model — it's genuinely a separate tool with its own concepts, not just "the same compiler with extra flags."

## Next

[IDE Overview](14-IDE-Overview)
