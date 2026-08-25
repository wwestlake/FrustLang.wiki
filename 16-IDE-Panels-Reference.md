# IDE Panels Reference

Every panel is dockable and can be dragged/rearranged. The layout you leave the IDE in is remembered between sessions.

## Project Explorer
A file tree for browsing and opening files in your current project.

## Code Editor
Where you actually write `.frust`/`.fr` source, with Frust-aware syntax highlighting.

## AST & Metadata Inspector
Shows the parsed AST of whatever file is currently open in the editor — useful for understanding exactly how the parser sees your code, especially while you're still getting a feel for Frust's grammar.

## Frust Context
Contextual/reference information about your current project.

## Frate Package Manager
A panel for managing your project's dependencies via `frate` (see [Standard Library](13-Standard-Library)) without leaving the IDE.

## AI Assistant
An in-IDE chat assistant panel.

## Plugins
Discovers, lists, and loads Frust plugins that run directly inside the IDE's own process. Full detail: [IDE Plugin System](15-IDE-Plugin-System).

## Console & Output REPL
Shows compiler output (build errors, warnings), and doubles as a REPL for evaluating Frust expressions directly without a full compile.

## OS Terminal
A regular OS shell, embedded in the IDE — for running builds, git commands, or anything else you'd normally reach for a separate terminal window for.

## Next

[Building the IDE from Source](17-IDE-Building-From-Source)
