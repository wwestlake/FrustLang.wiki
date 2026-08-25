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
`src\main.fr` source file. We want the standard library's friendly printing
functions, so add `core` to this pod:

```text
frate add core 1.0.0
```

## The Entrance Hall

Open `src\main.fr`. Replace its contents with this:

```frust
import core, "current";

struct Room { name: String, description: String }

fn main() -> i64 = {
    let start: Room = Room {
        name: "Entrance Hall",
        description: "A cold stone hall. Torches flicker on the walls."
    };
    println_str(start.name);
    println_str(start.description);
    0
}
```

`Room` is a struct: a named shape for related fields. `start.name` reads one
field. FRust function bodies use `= { ... }`; the final `0` is the exit code.

Now invoke the tool that builds and runs your pod:

```text
frate run
```

It prints:

```text
Entrance Hall
A cold stone hall. Torches flicker on the walls.
```

The verified copy of this first program is
`examples/tutorial-first-program/src/main.fr` in the FRust repository.

## Continue

Previous: [Home](Home) | Next: [Give the Room a Voice](12-Give-the-Room-a-Voice)
