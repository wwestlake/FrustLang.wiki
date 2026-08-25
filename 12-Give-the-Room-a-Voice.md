# Give the Room a Voice

The entrance hall works, but `main` is doing two jobs: creating a room and
explaining how to describe one. That is how a tiny dungeon becomes a pile of
nearly identical `println_str` calls.

Replace `src/main.fr` with:

```frust
import core, "current";

struct Room { name: String, description: String }

fn describe(room: Room) -> i64 = {
    println_str(room.name);
    println_str(room.description);
    0
}

fn main() -> i64 = {
    let map_room: Room = Room {
        name: "The Map Room",
        description: "Someone labeled the danger zone 'probably fine.'"
    };
    describe(map_room);
    0
}
```

`describe` takes a `Room` and works for any room we hand it. Reusable code is
the sort of laziness a dungeon author should cultivate.

Run `frate run`. It prints:

```text
The Map Room
Someone labeled the danger zone 'probably fine.'
```

The verified snapshot is `examples/tutorial-dungeon/02-room-voice/src/main.fr`.

## Continue

Previous: [The Entrance Hall](11-The-Entrance-Hall) | Next: [The Cellar Door](13-The-Cellar-Door)
