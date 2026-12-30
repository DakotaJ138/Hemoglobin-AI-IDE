# 06. Dynamic interface architecture

**The workspace is a document.** The shell draws whatever the document says. Claude changes the document, never the shell's code. That is why no restart is needed.

## Tested

The probe described a workspace in JSON, drew it with Blood's UI, then swapped in a second description. **Verified** on Linux:

| Before | After |
|---|---|
| ![Conversation and game side by side](images/workspace-before.png) | ![Game above the conversation, performance on the right](images/workspace-after.png) |

- Decode plus layout took about **0.2 ms** for this small tree, excluding drawing.
- The Stop button and the app's state kept working after the move.
- These are real renders by Blood's Linux GPU path, using a software GPU. Panels are empty on purpose. The shortened titles come from the probe's simplified text measuring.

**On Windows**, in a real window, 236 switches typically took 0.5 ms and at worst 1.5 ms, not counting the wait for the screen to refresh. Text and state were kept.

Not shown: large workspaces or live video content.

## The document

```json
{
  "version": 12,
  "windows": [{
    "id": "main",
    "root": {
      "id": "root", "kind": "row", "children": [
        {"id": "left", "kind": "col", "size": "fill", "children": [
          {"id": "game", "kind": "preview", "size": {"part": 2}, "source": "engine:game"},
          {"id": "talk", "kind": "conversation", "size": {"part": 1}}
        ]},
        {"id": "perf", "kind": "metrics", "size": {"points": 240},
         "source": "engine:game/metrics", "visible": "run.active && run.purpose == 'test'"}
      ]
    }
  }],
  "style": {"accent": "#dc1f3a", "font_size": 14, "density": "comfortable"},
  "rules": [],
  "tools": []
}
```

This is the brief's own example: preview on top, conversation underneath, metrics on the right *while testing*. `visible` is a small safe expression over known facts, so the panel appears by itself without Claude being involved.

## Operations

Claude never sends a whole new layout. It sends operations against a known version:

| Operation | Effect |
|---|---|
| `add`, `remove`, `move`, `replace` | Change panels |
| `resize` | Fixed points, share of space, or fill |
| `set` | Title, data source, options, visibility rule |
| `style` | Colors, type, spacing, for everything or one panel |
| `window_open`, `window_move`, `window_close` | Other windows and displays |
| `bind` | Connect an event to an action |

```json
{"base": 12, "why": "User asked for the game on top",
 "ops": [{"op": "move", "id": "game", "to": "left", "index": 0},
         {"op": "resize", "id": "game", "size": {"part": 2}}]}
```

A batch succeeds completely or changes nothing. Core checks that:

1. the base version is current, otherwise Claude gets the latest and tries again;
2. every id, kind and data source exists;
3. sizes fit the display and text stays readable;
4. the conversation and Stop control remain reachable;
5. limits on panels and update rates hold.

A refused batch returns a specific reason, so Claude can correct it.

## Rules that protect the user

- **Conversation and Stop can be moved, restyled or shrunk, but not removed.** A reserved shortcut always restores them.
- **Undo is instant**, by button, shortcut or saying so. It needs no Claude call.
- **The user's hands win.** If someone is dragging or typing, Claude's change waits. Manually sized panels are marked, and Claude leaves them alone unless asked.
- **Panels keep their identity.** Moving a panel keeps its scroll position, text and running content.
- **The keyboard stays where it was.** On Windows, moving a panel made its text field lose keyboard focus, though not its text. Handing focus back right after the switch fixed it. Shell must do this after every layout change, so a sentence being typed is never cut off.
- **Safe start.** Holding a key at launch opens a plain default layout.

Layouts are saved per project and named: "testing", "sketching", "review". Display details are kept locally, and a missing monitor's panels return to the main window.

## Panel kinds

MVP: `conversation`, `tasks`, `preview`, `metrics`, `chart`, `vectors`, `inspector`, `log`, `code`, `diff`, `text`, `controls`.
Later: `terminal`, `web`, `image`, `timeline`, `graph`, `scene3d`, `sketch`.

Every kind publishes a schema of its options and data needs. That schema is what Claude reads and what Core validates.

## Making new tools

When no panel fits, Claude can make one. Use the simplest level that works:

| Level | What it is | Example | Limits |
|---|---|---|---|
| 1. Composed | Existing widgets plus data bindings, in JSON | Sliders for spring stiffness beside a force chart | Safe by construction |
| 2. Scripted | Level 1 plus sandboxed Lua | A tuner that sweeps values and marks the best | Step and memory limits; no file or network access; can act only through allowed operations |
| 3. Compiled | A Blood program in its own process | A custom level editor | Goes through build, tests and permission like any other code |

Blood's `ui` draws in one process, so level 3 tools appear through the same route as previews.

Tools are saved in `.hemoglobin/tools/`, versioned, and can be promoted for use in other projects.

## Known UI limits to design around

Blood's canvas holds 256 strokes and 128 triangles per canvas, with a separate triangle route for more, and 1,024 image slots (**Documented**). Dense charts need batching or an image. Linux has no screen reader support yet.
