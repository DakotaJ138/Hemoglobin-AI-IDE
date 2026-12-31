# 08. Live preview and runtime modification

Previews run in separate processes. A crash in the user's game cannot take down the conversation.

## What is built

**A product is a Blood package in a project folder**, such as `game/`, with a `State`, a `draw` and an `on`, like [panels made on request](06-dynamic-interface.md#panels-are-made-not-built-in). There is an example in [`examples/car`](../examples/car). Hemoglobin runs it in the window and gives Claude these functions:

| Function | What it does |
|---|---|
| `product_show` | Builds the folder and runs it in the window. From then on it is built again whenever its files change |
| `product_tune` | Gives the running program other values at once, without building |
| `product_try` | Runs it without a window, much faster than real time, with several sets of values and scripted input, and returns lowest, highest, mean and samples of any part of its state |
| `panel_read`, `look` | Its state as text, or a picture |

- **Its state goes on in the new version.** Numbers that decide the feel live in a part called `tune`, and there the source wins.
- **A version that doesn't build changes nothing.** The last good one goes on, and the title says so.
- **Values that are only tried are marked** "not saved yet" until the source has them.
- **What the person does reaches Claude in words**, with their next message. A product says it itself, such as "lifted the car 1.2 m and dropped it, it bounced 4 times"; otherwise Claude hears what was clicked or dragged.
- **Any made panel can follow a product's state** about ten times a second, for a graph of forces or a readout of speed.
- It can't use files, network or other programs. The compiler refuses it otherwise.

**A program of its own.** `product_export` builds the same product with a small window runner and puts it in `build/` in the project, where git ignores it. It keeps its state between runs. It takes about 15 seconds on our Linux machine.

**Not built:** sound, images and 3D, touch and game controllers, time controls, a second window. The rest of this page is the design these come from.

## Use the fastest method that works

| Level | Change | How | Expected feel | Status |
|---|---|---|---|---|
| 1 | A value, such as spring stiffness | `engine_set` on the live object | Instant | Design |
| 2 | Scene, asset, script, web page | Reload that item | Under a second | Design |
| 3 | Code | Rebuild, start new process, restore saved state, swap | About build time plus start | Rebuild part **Verified**: 0.13 to 0.14 s for a tiny module on Linux |
| 4 | Data structure changed so state cannot carry over | Restart the preview and say so | Seconds | Design |

Claude picks the level; the panel shows which was used. Values changed live are marked **not saved** until written to source. Otherwise a good tuning session would vanish at the next build.

## Why process swap and not in-place reload

Blood has a built-in hot reload system, but its host option works on Linux and macOS only (**Documented**). On Windows we swap processes:

1. Build the new version while the old one keeps running.
2. If the build fails, keep the old one and show the error.
3. Ask the old process to save its state as versioned JSON.
4. Start the new process hidden, restore the state, and wait for its first frame.
5. Swap the panel. End the old process.

This works for any engine. Loading a rebuilt library into a running program also worked on Linux (**Verified**) and is worth testing on Windows for large projects.

## The result should feel real

The output panel is not a picture of the product. It is the product, running, and the person can handle it.

| Product | What handling it means |
|---|---|
| Game | Play it. Grab the car, lift it, drop it, feel the suspension settle |
| CAD part | Turn it, pull on it and see it bend, slide the mating part into place, cut it open |
| App or website | Use it as its users will |
| Simulation | Push, heat or load it and watch it respond |

**Two paths from one touch:**

1. **To the product, at once.** Input goes straight to the running engine, never through Claude. The goal is a response within one or two screen frames.
2. **To Claude, as meaning.** The engine reports what was touched and what happened: "lifted the rear left wheel 12 cm, dropped it, it bounced four times". The person adds "too bouncy" and Claude knows exactly what they felt.

**Handling expresses intent; Claude does the work.** If someone pulls a handle outward, the shape follows their hand as a trial. Claude then works out the proper change, checks it against strength and other goals, and builds it. Trials are marked as such and vanish unless kept. This differs from manual editing: no precision, tool or knowledge is required.

What makes it feel physical: believable weight and resistance, natural sound where it helps, true scale, and no waiting. Engines therefore offer an `interact` operation, and the panel can fill the window or a second screen so nothing stands between the person and the product. Touch screens, pens and game controllers come after mouse and keyboard.

## Showing it in the workspace

| Method | Good for | Condition |
|---|---|---|
| **A. Structured scene.** The engine sends shapes and values, Shell draws them | 2D games, diagrams, physics, CAD outlines, force views | Uses only parts already tested. **MVP choice** |
| **B. Shared images.** The engine draws, Shell shows the picture | 3D, arbitrary graphics | Blood has a route for outside pixels on Windows (seen in source). Speed unknown |
| **C. Embedded window.** The preview's own window sits inside a panel | Existing desktop apps, web pages | Needs a Windows layer; hard to clip or cover with other panels |
| **D. Separate window** beside the workspace | Fallback | Always possible |

For B, plain copying of 1920x1080 at 60 frames is about 500 MB per second (1920 × 1080 × 4 bytes × 60). That may be acceptable but needs measuring. Sharing GPU textures avoids it at the cost of more Windows-specific code. Phase 0 measures this.

## How Claude sees the result

Pictures alone are weak evidence. Claude gets three views:

1. **State:** exact object values from the engine.
2. **Measurements over time:** for example, wheel force for the last 5 seconds, summarized.
3. **Image:** `preview_look` returns a PNG. Blood saved correct window images without a display in our test (**Verified** on Linux).

## By type of project

| Project | Preview | First available |
|---|---|---|
| 2D game or simulation | Structured scene | MVP |
| Build status, tests, logs, metrics | Native panels | MVP |
| Web app | Real browser window first, WebView2 panel later | After MVP |
| Desktop app | Separate or embedded window | After MVP |
| 3D game or scene | Shared images | Engine phase |
| CAD part | Mesh view with selectable features | Engine phase |

## Time controls

Claude can run, pause, step, restart, change speed and return to a moment, as far as the engine supports each. The person asks for these in words. The preview itself stays usable, because playing the game is how they judge it. An engine that is not repeatable says so, and Claude must not claim an exact before-and-after comparison from it.
