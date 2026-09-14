# Frust Language Reference

Frust is a statically-typed, expression-oriented language that compiles via LLVM.
It is designed for systems work, audio DSP, real-time graphics, and IDE plugin development.
It is **Windows-only**. There is no Linux or Unix target.

This reference describes the language as it is **actually implemented**.
The grammar files (`grammar/frust.y`, `grammar/frust.l`) are the authoritative source.
Where something is parsed but not yet fully implemented in code generation, that is noted explicitly.

---

## How to Read This Reference

Every code example in this book is drawn from real, working Frust source that has been compiled and verified.
If a pattern is not shown here, do not assume it works.

---

## Build Tool: Frate

Frust projects are called **pods**. Every pod has a `frate.json` manifest.

```json
{
  "name": "my_pod",
  "version": "0.1.0",
  "dependencies": {
    "frust_core": "0.3.1"
  }
}
```

Entry points:
- Executable pods: `src/main.fr`
- Library pods: `src/lib.fr`

Common frate commands:

```
frate build
frate run
frate package
frate install-local
frate update
frate cache-dir
```

---

## Chapters

1. [Lexical Basics](./01-Lexical-Basics.md)
2. [Types](./02-Types.md)
3. [Functions](./03-Functions.md)
4. [Variables and Statements](./04-Variables-and-Statements.md)
5. [Expressions and Control Flow](./05-Expressions-and-Control-Flow.md)
6. [Structs](./06-Structs.md)
7. [Enums and Match](./07-Enums-and-Match.md)
8. [Interfaces and Impl Blocks](./08-Interfaces-and-Impl.md)
9. [Generics](./09-Generics.md)
10. [Smart Pointers](./10-Smart-Pointers.md)
11. [Collections](./11-Collections.md)
12. [Closures](./12-Closures.md)
13. [Effects](./13-Effects.md)
14. [Pods and Use](./14-Pods-and-Use.md)
15. [Worked Examples](./15-Worked-Examples.md)
