# Chapter 14: Pods and Use

## What is a Pod?

A pod is a Frust project — the unit of compilation and distribution.
Every pod has a `frate.json` manifest and a `src/` directory.

| Entry point | Use |
|---|---|
| `src/main.fr` | Executable pod |
| `src/lib.fr` | Library pod |

## frate.json

```json
{
  "name": "my_app",
  "version": "0.1.0",
  "dependencies": {
    "frust_core": "0.3.1",
    "frust_linalg": "0.1.0"
  }
}
```

## Using a Pod

Import a pod with `use`:

```frust
use frust_core;
use frust_linalg;
```

The pod name must match the `name` field in its `frate.json`.
The version is declared in your `frate.json`, not at the `use` site.

After `use`, the pod's public symbols are available by their bare names:

```frust
use frust_linalg;

fn main() -> i64 = {
    let v: Vec3f = vec3f(1.0, 2.0, 3.0);
    let len: f32 = vec3f_length(v);
    0
}
```

## Using a Sibling File

Within a pod, use `use self::` to include a sibling source file:

```frust
// In src/lib.fr
use self::vector;
use self::matrix;
use self::scalar;
```

This tells frate to compile `src/vector.fr`, `src/matrix.fr`, and `src/scalar.fr`
as part of the same pod.

## Explicit Cross-Pod Import

For exact-version control (usually only needed in tools and tests):

```frust
import frust_linalg, "0.1.0";
import frust_core, "current";   // "current" reads the version from your frate.json
```

Prefer `use pod_name;` in normal code.

## Frate Commands

```
frate build              Build the pod in the current directory
frate run                Build and run (executable pods only)
frate package            Package a library pod into a .frpod file
frate install-local      Install a .frpod into the local frate cache
frate update             Fetch/update dependencies from the registry
frate cache-dir          Print the current cache directory path
```

## Pod File Layout

```
my_pod/
  frate.json
  src/
    lib.fr          (library entry)  OR
    main.fr         (executable entry)
    helpers.fr      (use self::helpers; in lib.fr or main.fr)
```

## Publishing a Pod

1. `frate build` — build and verify
2. `frate package` — create the `.frpod` archive
3. `frate install-local` — install locally for testing
4. Test a consumer pod that depends on it
5. Publish to the registry (requires explicit confirmation)

Never publish without first verifying the pod works when installed
from the registry by a fresh consumer pod.
