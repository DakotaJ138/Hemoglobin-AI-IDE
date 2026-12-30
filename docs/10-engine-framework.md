# 10. Extensible engine framework

Every engine, from a 2D game to a CAD kernel, connects through **one protocol**. Claude learns one way to look at and change live things.

**Built so far:** [products in the window](08-live-preview.md#what-is-built), which cover `get`, `set`, `step`, `observe`, `scene` and `interact` for programs written with Hemoglobin's kit. Separate engines are design.

## Built for an AI operator

Existing engines were designed around a person at a screen. Ours are not. **An engine here is a set of functions with no interface of its own.**

| Human-first tool | AI-first tool |
|---|---|
| Menus, tools, dialogs | Typed functions with units and limits |
| Look at it and judge | Measurements: volume, stress, clearance, frame time |
| Try one change at a time | Try many variations in one call and rank them |
| Error dialog | Exact cause, place and allowed values |
| Undo by hand | Snapshot and restore around every trial |
| Draw a contour | State goals and limits, compute the contour |

Claude turns the request into **measurable checks**, produces a result, measures it, corrects it, and only then shows it. Matters of taste go to the person as finished versions to react to.

## Shape

An engine is a separate program that Core starts, exchanging JSON messages over pipes. **Engines are written in Blood.** Large data such as images and meshes travels as files or shared memory, referenced by name.

A crash stays contained, and one engine can be replaced without touching the others. Because engines share a language with Hemoglobin and with user projects, Claude can read an engine, fix it and extend it, not merely operate it.

## Operations

| Operation | Purpose | Required? |
|---|---|---|
| `describe` | Name, version, abilities, object types, units | Yes |
| `list`, `get` | Find and read objects | Yes |
| `set` | Change properties, checked against type and range | Yes |
| `run`, `pause` | Control execution | If it runs |
| `step` | Advance an exact amount | If it can |
| `observe` | Stream values, with a rate and duration limit | Yes |
| `scene` or `image` | Something to show | One of them |
| `interact` | Take the person's grab, push or play input directly, and report what it meant | If it shows something |
| `snapshot`, `restore` | Save and return to a state | If it can |
| `invoke` | Named actions such as "add fillet" or "bake lighting" | Optional |
| `commit` | Turn live changes into source | Optional |

Objects have readable paths and typed properties:

```json
{"path": "car/wheels/rear_left", "type": "Wheel",
 "properties": {
   "spring_stiffness": {"value": 18000, "unit": "N/m", "min": 1000, "max": 80000, "writable": true},
   "suspension_force": {"value": 3121.4, "unit": "N", "writable": false}}}
```

Units and ranges are not decoration. They stop Claude confusing N/m with N/mm, and they let Claude search safely within limits.

An engine says what it cannot do. Missing abilities are listed in `describe`, never faked.

## The correction loop

1. **Observe** the problem as numbers: rear wheels overshoot by 40%.
2. **Snapshot**, so every trial starts equal.
3. **Change** one live value.
4. **Step** the same scenario.
5. **Compare** with the goal and earlier trials.
6. **Commit** the best values to source, rebuild and check again from source.

Step 6 keeps a live fix from being mistaken for a finished one.

## Manifest

```json
{"id": "scene2d", "protocol": 1, "start": ["engines/scene2d/scene2d"],
 "abilities": ["scene", "step", "snapshot", "commit"],
 "project_files": ["*.scene.json"],
 "permissions": {"files": "project", "network": false}}
```

Engines get no more access than their manifest states, and the user approves it on installation.

## Candidates by field

**None of these was run in this study.** Details come from their own docs, source and licenses.

| Field | First Blood candidate | Alternatives in Blood | Notes |
|---|---|---|---|
| 2D scenes and games | Our own `scene2d` | `bitey` | Small, and proves the protocol |
| 2D and 3D rigid physics | `blood-physics` (MIT) | `bbox3d` (MIT) | Has wheel joints with suspension, and Windows in its CI. It lacks snapshots, so we would rebuild state. `bbox3d` documents snapshots |
| 3D games | `SANG` (MIT) | Blood Engine by asde2 (MIT) | Scenes are text files that a command can check and render without a window, which suits Claude |
| CAD | `garnet` (Apache-2.0) | `Hemaform` (GPL-3.0) | Feature history and STEP export. Builds on Linux or WSL, so Windows needs work |
| 3D assets | `blood-gltf` (MIT) | | |
| Engineering simulation | Our `sparse` and `elements` libraries | | Blood projects for this exist, but those we checked have no license. The hardest field. Results need units and a stated error, and must not be presented as certified |
| Web | Blood's `http` and web UI target | | Pages are shown by the system browser or WebView2 |
| Desktop software | Blood `ui` test and screenshot tools | | |
| Scientific plots | Native panels | | |
| Automation | Task runner | | Real devices always need approval |

Mature C++ engines are deeper than these today, especially in CAD and simulation. We close the gap library by library, in the order given in [Blood libraries](15-blood-libraries.md). In return, Claude can work on every layer.

Hemoglobin's panels only display what an engine holds. They never become a second place to edit it.

## Proving an engine

A shared test suite runs against each engine: every advertised ability works, bad values are refused, `restore` really restores, it stops when told, and it survives being ended suddenly. An engine that fails is not offered to Claude.

**Do not design the protocol from one example.** Version 1 stays marked experimental until 2D scenes, 3D physics and one CAD engine have all used it.
