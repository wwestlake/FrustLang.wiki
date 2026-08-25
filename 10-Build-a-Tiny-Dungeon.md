# Tutorial

We are building a small dungeon crawl one working FRust program at a time.
It begins as one room, which is not a great dungeon yet, but it is a much
better program than an empty folder.

FRate is FRust's project tool. A FRust project is called a **pod**: it has a
`frate.json` manifest, source files, and a declared kind. Start in the folder
where you keep projects and ask FRate to make an executable pod:

```text
frate new tiny_dungeon
cd tiny_dungeon
```

`frate new` creates `tiny_dungeon` with an executable `frate.json` and a
`src\main.fr` source file. Before we change anything, make sure the fresh
project itself can build and run:

```text
frate build
frate run
```

The generated `src\main.fr` is deliberately small:

```frust
// Frust pod: tiny_dungeon

fn main() -> i64 = {
    0
}
```

It has no program output yet. A clean `frate run` means FRate compiled the
one source file, linked the executable, and ran it successfully. Now we have
a healthy project to turn into a dungeon.

## Continue

Previous: [Home](Home) | Next: [The Entrance Hall](11-The-Entrance-Hall)
