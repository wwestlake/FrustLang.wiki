# Frust

Frust is a compiled, systems-level programming language built to be fast, embeddable, and explicit about memory — no garbage collector, no hidden runtime cost, and no ambiguity about when cleanup happens. It compiles to native x86 and also supports JIT compilation, meaning Frust code can run inside a host application just as easily as it runs standalone.

This wiki is the home for Frust's documentation and design notes — including a full, hands-on language tutorial, written for developers who are new to Frust's syntax specifically (not to programming in general).

## Tutorial

1. [Getting Started](01-Getting-Started) — building the compiler, your first program
2. [Variables and Types](02-Variables-and-Types)
3. [Functions](03-Functions)
4. [Structs](04-Structs)
5. [Control Flow](05-Control-Flow)
6. [Memory and Ownership](06-Memory-and-Ownership) — `own`, `shared`, `raw`
7. [Interfaces](07-Interfaces)
8. [Generics](08-Generics)
9. [Collections](09-Collections) — `Vector<T>`
10. [Result and Option](10-Result-and-Option)
11. [Closures](11-Closures)
12. [Live Metaprogramming](12-Metaprogramming) — `quote`/`unquote`/`build_time`
13. [Standard Library](13-Standard-Library) — what `core` gives you, and `frate`

### The IDE

14. [IDE Overview](14-IDE-Overview)
15. [IDE Plugin System](15-IDE-Plugin-System)
16. [IDE Panels Reference](16-IDE-Panels-Reference)
17. [Building the IDE from Source](17-IDE-Building-From-Source)
18. [Writing Your First Plugin](18-IDE-Writing-Your-First-Plugin)

Every code example in this tutorial has been run through the real compiler and checked against its actual, hand-predicted output before publishing — not just written from the grammar.

## Key features

**Deterministic memory, no garbage collector**
Ownership in Frust is explicit and enforced by the compiler. A value is either singly owned — freed automatically the moment it goes out of scope — or shared through real, deterministic reference counting, freed the instant its count hits zero. There's no collector running in the background, no stop-the-world pause, and no guessing about when a destructor fires.

**Real interfaces, real dynamic dispatch**
Frust has `interface`/`impl` with genuinely enforced conformance and real runtime dispatch — not duck typing. A type explicitly declares what it implements, the compiler checks it, and a function that accepts an interface-typed value dispatches to the correct implementation at runtime, no inheritance hierarchy required.

**Generics that actually specialize**
Generic functions and structs are monomorphized — every concrete use gets its own compiled, specialized version, the same strategy Rust and C++ use. No boxing, no type erasure, no hidden runtime cost for using them.

**Metaprogramming that runs live**
Frust supports code that builds and compiles other code — not just once at build time, but while a program is already running. Because a running Frust program shares a process with the compiler that built it, a program can generate new code from live data, JIT-compile it on the spot, and call the result immediately.

**Built to be embedded**
Frust links and executes in-process, so a host application can load Frust code, JIT-compile it, and call directly into it in the same address space — no subprocess, no serialization. The repo's own JUCE-based IDE is a real example: it hosts Frust plugins directly.

## Where to go from here

- [Repository](https://github.com/wwestlake/FrustLang) — source, build instructions, and project layout
- [FRUST_LANG_SPEC.md](https://github.com/wwestlake/FrustLang/blob/master/projects/01_language_paradigms/02_functional/FRUST_LANG_SPEC.md) — the language specification
- [LANGUAGE_GAPS.md](https://github.com/wwestlake/FrustLang/blob/master/projects/01_language_paradigms/02_functional/LANGUAGE_GAPS.md) — an honest, actively-maintained log of what's done, partial, and open
- [r/FrustLang](https://www.reddit.com/r/FrustLang/) — community discussion

## License

Frust is open source under the MIT license. Take it, use it, extend it, or build something commercial on top of it.
