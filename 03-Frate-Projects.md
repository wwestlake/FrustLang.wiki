# Frate Projects

A runnable Frust project is a **pod**: a folder containing `frate.json` and
source files. From the directory where you keep projects:

```text
frate new tiny_dungeon
cd tiny_dungeon
frate add core 1.0.0
frate build
frate run
```

`frate.json` records the pod's name, version, kind, and dependencies.
`frate run` builds the pod and runs its executable. The tutorial uses this
same workflow for every chapter.
