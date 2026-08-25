# Writing Your First Plugin

Let's write a minimal plugin from scratch and load it into the IDE.

## The plugin

Create `hello_world.frust`:

```frust
manifest "{\"name\":\"hello_world\",\"version\":\"0.1.0\",\"description\":\"A minimal demo plugin.\",\"entryPoints\":[\"on_init\",\"greet\"]}";

pub fn on_init() -> i64 = {
    111
}

pub fn greet(x: i64) -> i64 = {
    x + 1
}
```

A few things that are non-negotiable for any plugin, worth calling out explicitly:

- The `manifest "...";` line is **mandatory** — a plugin with no manifest is refused outright ("no manifest, no load"). It's a plain string literal, so any `"` inside the JSON has to be escaped (`\"`).
- **`entryPoints`** lists which `pub fn`s you're exposing as the plugin's actual callable surface — list `on_init` and `greet` here since both are meant to be called from outside.
- **`on_init`** is a convention, not a language keyword: if a plugin defines a `pub fn on_init()`, the host calls it automatically right after loading. `hello_world.frust`'s `on_init` just returns `111` — a plugin with real setup work (registering event handlers, allocating state) would do that here instead.
- **`greet`** is an ordinary function — nothing plugin-specific about its own body. `x + 1` is deliberately trivial so it's easy to verify the whole load-and-call path is actually working.

## Loading it

1. Put `hello_world.frust` in the IDE's built-in `plugins/` folder (or wherever you've configured the IDE to scan — see [IDE Plugin System](15-IDE-Plugin-System)).
2. Open the **Plugins** panel. Your plugin should now appear in the discovered list, with its manifest's name/version/description shown.
3. Click **Load**. `on_init` runs automatically — you should see its return value (`111`) reflected in the panel.
4. Use the panel's **Call** box to call `greet` with an argument, e.g. `5` — you should get `6` back.

## Where to go from here

The four real plugins that ship with the IDE (`plugins/linter.frust`, `plugin_generator.frust`, `metrics.frust`, `symbol_finder.frust`) are worth reading once this one makes sense — they're real, permanent parts of the IDE, not toy examples, and show the same pattern applied to genuinely useful tools. `linter.frust` in particular is a good next read: it does real text scanning (checking for `TODO`/`FIXME` markers) using nothing but the pattern shown here.
