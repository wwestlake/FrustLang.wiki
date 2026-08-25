# Build Frust From Source

This page is for contributors and toolchain work. To write Frust, use a
release ZIP and go straight to the tutorial.

You need LLVM through vcpkg, CMake, Visual Studio 2022 C++, and WinFlexBison.
Clone the repository with its standard-library submodule:

```text
git clone --recurse-submodules https://github.com/wwestlake/FrustLang.git
```

From the repository root:

```text
cd projects\01_language_paradigms\02_functional
cmake --preset windows-vcpkg
cmake --build build --config Debug
```

The preset supplies the LLVM and WinFlexBison locations. The tools are written
to the repository's `bin\Debug` directory.
