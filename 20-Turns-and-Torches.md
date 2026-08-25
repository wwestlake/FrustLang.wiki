# Turns and Torches

We do not have a full command parser yet. First we need a trustworthy turn
loop. Every good adventure begins with a small loop and an increasingly
worried lantern.

Replace `src/main.fr` with:

```frust
import core, "current";

struct Adventurer { name: String, lantern_turns: i64 }

fn take_turns(adventurer: Adventurer) -> i64 = {
    let mut turn: i64 = 1;
    while (turn <= adventurer.lantern_turns) {
        println_str("The lantern flickers on turn:");
        println_i64(turn);
        turn = turn + 1;
    };
    0
}

fn main() -> i64 = {
    let agent_86: Adventurer = Adventurer { name: "Agent 86", lantern_turns: 3 };
    take_turns(agent_86);
    0
}
```

`let mut` permits reassignment. `while` continues while its condition is true,
and its trailing semicolon ends the statement before the function result.

Run `frate run`. It prints turns `1`, `2`, and `3`.

The verified snapshot is `examples/tutorial-dungeon/04-turn-loop/src/main.fr`.
This is the end of the first arc: data, functions, a branch, and mutable
state. We add commands, inventory, and save/load only when their code is just
as runnable and release-verified.

## Continue

Previous: [The Cellar Door](13-The-Cellar-Door) | Next: [Home](Home)
