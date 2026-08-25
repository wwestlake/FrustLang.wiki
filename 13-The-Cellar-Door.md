# The Cellar Door

A dungeon with no exits is a building. A dungeon with one locked exit is a
story.

Replace `src/main.fr` with:

```frust
import core, "current";

struct Exit { label: String, locked: bool }

fn describe_exit(exit: Exit) -> i64 = {
    println_str(exit.label);
    if (exit.locked) {
        println_str("The door is locked. It is enjoying this.");
    } else {
        println_str("The door is open. Suspiciously open.");
    };
    0
}

fn main() -> i64 = {
    let cellar_door: Exit = Exit { label: "A brass cellar door", locked: true };
    describe_exit(cellar_door);
    0
}
```

`bool` is `true` or `false`. `if` picks a branch at runtime. The semicolon
after the whole `if` is required because this is a statement before the final
`0`.

Run `frate run`. It prints:

```text
A brass cellar door
The door is locked. It is enjoying this.
```

The verified snapshot is `examples/tutorial-dungeon/03-locked-exit/src/main.fr`.

## Continue

Previous: [Give the Room a Voice](12-Give-the-Room-a-Voice) | Next: [Turns and Torches](20-Turns-and-Torches)
