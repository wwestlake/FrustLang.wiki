# IDE Plugin System

The IDE isn't just written in C++ with a fixed feature set — it's a real `frust_plugin_host` consumer. Frust plugins run in-process, JIT-compiled, called directly as function pointers, the same mechanism described in [Built to be embedded](14-IDE-Overview). Four real plugins ship with the IDE today: a linter, a plugin skeleton generator, a code metrics reporter, and a symbol finder.

## Every plugin needs a manifest

"No manifest, no load" is an enforced rule — a `.frust`/`.fr` file with no embedded manifest simply can't be loaded as a plugin, no exceptions:

```frust
manifest "{\"name\":\"linter\",\"version\":\"0.1.0\",\"description\":\"Flags outstanding TODO/FIXME/HACK markers\",\"entryPoints\":[\"has_todo\",\"has_fixme\"]}";
```

The manifest is a JSON string (embedded as a plain Frust string literal — hence the escaped quotes). `entryPoints` lists which `pub fn`s the plugin is exposing as its actual callable surface.

## A plugin file is self-contained

A plugin can't `use` the standard library — `frust_plugin_load()` compiles exactly one file, and `use self::` only resolves through `frate`'s multi-file build (see [Standard Library](13-Standard-Library)). So a plugin declares its own `extern fn`s directly for whatever it needs, even functions the standard library also wraps:

```frust
extern fn strstr(haystack: String, needle: String) -> String;

fn contains(haystack: String, needle: String) -> bool = {
    strstr(haystack, needle) != null
}

pub fn has_todo(text: String) -> i64 = {
    if (contains(text, "TODO")) { 1 } else { 0 }
}
```

## The Plugins panel

The IDE's Plugins panel scans a built-in `plugins/` folder, reads every file's manifest (without loading or linking it — a fast, safe "preview"), and lists what's available with real metadata: name, version, description, and whether it's actually compatible with this host (a plugin can declare `requiredHostFunctions` it needs the host to provide; the panel shows you exactly why an incompatible plugin can't load, rather than just hiding it). Clicking **Load** on a row is what actually compiles, links, and calls that plugin's `on_init`.

You can also mark a discovered plugin **auto-load** — a persisted setting, so it loads automatically every time the IDE starts, without a manual click.

## Next

[IDE Panels Reference](16-IDE-Panels-Reference)
