# Building the IDE from Source

Like `frust_compiler` itself, the IDE (`02_juce_language_host`) has no prebuilt binaries yet — you build it from source, on Windows.

## Prerequisites

- Everything Frust core needs (see the main [README](https://github.com/wwestlake/FrustLang)'s Building section) — LLVM (via vcpkg), WinFlexBison, Visual Studio 2022.
- A [JUCE](https://juce.com) install.

## Configuring

Unlike Frust core, the IDE project doesn't have its own `CMakePresets.json` — you configure it directly, passing the same kind of paths the core preset uses under the hood:

```
cd projects/02_juce_language_host
cmake -B build ^
    -DCMAKE_PREFIX_PATH=<path to your vcpkg LLVM install> ^
    -DFLEX_EXECUTABLE=<path to win_flex.exe> ^
    -DBISON_EXECUTABLE=<path to win_bison.exe> ^
    -DFRUST_WINFLEXBISON_DIR=<your WinFlexBison install directory> ^
    -DJUCE_PATH=<path to your JUCE install>
```

## Building

```
cmake --build build --config Debug
```

`02_juce_language_host` pulls in Frust core directly via `add_subdirectory` (a relative path to `../01_language_paradigms/02_functional`), so the repository's `projects/` layout needs to stay intact — this isn't a standalone project you can relocate on its own.

The built `frust_ide.exe` ends up in the repository's top-level `bin/Debug/` (or `bin/Release/`) directory, alongside `frust_compiler.exe` and `frate.exe`.

## Next

[Writing Your First Plugin](18-IDE-Writing-Your-First-Plugin)
