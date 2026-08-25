# Install Frust

This page gets the tools onto your Windows machine. The tutorial begins
elsewhere, because a dungeon is hard enough without an installer walkthrough.

Download and extract the latest Windows x64 ZIP from the
[Releases](https://github.com/wwestlake/FrustLang/releases) page. It contains
`frust_compiler.exe`, `frate.exe`, and `frust_ide.exe`. Add its `bin` directory
to `PATH` if you want to run them from any terminal.

Frust release builds require the [Microsoft Visual C++
Redistributable](https://aka.ms/vs/17/release/vc_redist.x64.exe).

> **LLVM note:** You do not need LLVM to use the release compiler, `frate`, or
> IDE. LLVM is only needed when building Frust itself from source.

Run `frate` from the extracted `bin` directory to see its command list.

Next: [Frate Projects](03-Frate-Projects) or [Build a Tiny Dungeon](10-Build-a-Tiny-Dungeon).
