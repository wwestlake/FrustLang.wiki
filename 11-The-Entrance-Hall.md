# The Entrance Hall

Every dungeon starts somewhere. Ours starts in an entrance hall because
dropping the player into a pit is technically efficient but poor onboarding.

We want the standard library's friendly printing functions. From the
`tiny_dungeon` pod you just created, add `core`:

```text
frate add core 1.0.0
```

Now open `src\main.fr`. Replace its contents with this:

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

Run the pod again:

```text
frate run
```

It prints:

```text
Entrance Hall
A cold stone hall. Torches flicker on the walls.
```

The verified copy of this program is
`examples/tutorial-first-program/src/main.fr` in the FRust repository.

## Continue

Previous: [Tutorial](10-Build-a-Tiny-Dungeon) | Next: [Give the Room a Voice](12-Give-the-Room-a-Voice)
