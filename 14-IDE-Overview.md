# IDE Overview

Frust ships with its own IDE — a JUCE-based desktop app (`frust_ide.exe`), built specifically for Frust development rather than as a generic editor with a Frust extension bolted on. Its most distinctive feature: **it's a real, live `frust_plugin_host` consumer** — the IDE itself can be extended by loading Frust plugins directly into its own process (see [IDE Plugin System](15-IDE-Plugin-System)).

## Panels

The IDE is built around a dockable panel layout. The panels that ship today:

| Panel | What it's for |
|---|---|
| Project Explorer | Browse and open files in your project |
| Code Editor | Edit `.frust`/`.fr` source, with Frust-aware syntax highlighting |
| AST & Metadata Inspector | Inspect the parsed AST of the currently open file |
| Frust Context | Context/reference info about your project |
| Frate Package Manager | Manage dependencies via `frate` from inside the IDE |
| AI Assistant | An in-IDE chat assistant |
| Plugins | Discover, load, and call Frust plugins running in-process — see [IDE Plugin System](15-IDE-Plugin-System) |
| Console & Output REPL | Compiler output, and a REPL for evaluating Frust expressions directly |
| OS Terminal | A regular OS shell, embedded in the IDE |

Panels can be dragged, docked, and rearranged; the IDE remembers your layout between sessions.

## Building it yourself

See [Building the IDE from Source](17-IDE-Building-From-Source).

## Next

[IDE Plugin System](15-IDE-Plugin-System)
