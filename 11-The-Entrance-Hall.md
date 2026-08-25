# The Entrance Hall

Every dungeon starts somewhere. Ours starts in an entrance hall because
dropping the player into a pit is technically efficient but poor onboarding.

Create `frate.json`:

```json
{
  "name": "tiny_dungeon",
  "version": "1.0.0",
  "type": "bin",
  "description": "A very small dungeon crawl.",
  "exports": [],
  "dependencies": [{ "name": "core", "version": "1.0.0" }]
}
```

Then put this in `src/main.fr`:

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
field. Frust function bodies use `= { ... }`; the final `0` is the exit code.

Run `frate run`. It prints:

```text
Entrance Hall
A cold stone hall. Torches flicker on the walls.
```

The verified snapshot is `examples/tutorial-first-program/src/main.fr`.

## Continue

Previous: [Build a Tiny Dungeon](10-Build-a-Tiny-Dungeon) | Next: [Give the Room a Voice](12-Give-the-Room-a-Voice)
