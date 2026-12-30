# 06. Dynamic interface architecture

**The screen shows results and takes feedback. It is not a control panel.** Claude arranges it and does the work behind it ([why](../README.md#ai-first-not-human-first)).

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
- **Never move things mid-sentence.** If the person is typing or playing the preview, a layout change waits for a pause unless they asked for it.
- **Panels keep their identity.** Moving a panel keeps its scroll position, text and running content.
- **The keyboard stays where it was.** On Windows, moving a panel made its text field lose keyboard focus, though not its text. Handing focus back right after the switch fixed it. Shell must do this after every layout change, so a sentence being typed is never cut off.
- **Safe start.** Holding a key at launch opens a plain default layout.

Layouts are saved per project and named: "testing", "comparing", "review". Display details are kept locally, and a missing monitor's panels return to the main window.

## Panels are made, not built in

**Hemoglobin does not come with a whiteboard, a notepad or a timer. Claude makes a panel when someone asks for one.** This is the owner's rule. Only what Hemoglobin can't work without is built in:

| Kind | What it is |
|---|---|
| `conversation` | Messages and the box to type in |
| `tasks` | What Claude is doing and has done |
| `text` | Words from Claude, or something live: `log`, `changes` or a file |
| `made` | Anything else, written by Claude |

**How a panel is made (built):** Claude writes a small Blood program with three parts, a `State`, a `draw` and an `on` for what the person does. Core builds it, about 2 seconds the first time on our Linux computer, and the window runs it. If it doesn't build, Claude gets the errors and corrects it.

- It runs as its own process, so a mistake in it can't take the window down.
- The window talks to it directly, so a line follows the hand.
- Its state is kept. A drawing is still there after a restart, and after Claude changes the panel.
- Claude can read that state as text, or look at a picture of the panel.
- Its package is given no access to files, network or other programs, and the compiler refuses it otherwise.
- Its source is kept in `.hemoglobin/panels/`, so it travels with the project.

Phase 3 adds `preview` for the running product, by the same route.

**Touching is feedback.** The person can click, mark, grab, push or try anything in the result. How that works is in [Live preview](08-live-preview.md#the-result-should-feel-real).

Every kind publishes a schema of its options and data needs. That schema is what Claude reads and what Core validates.

## Making new tools

Most new tools are functions that Claude writes for itself and calls directly, with nothing on screen. A panel is added only when the person needs to see something. When no panel fits, Claude can make one. Use the simplest level that works:

| Level | What it is | Example | Limits |
|---|---|---|---|
| 1. Composed | Existing widgets plus data bindings, in JSON | Force chart beside the running game | Safe by construction |
| 2. Live Blood tool | A small Blood program that receives data and returns widgets | A search that tries 200 spring settings and shows the best three | Own process, with limits on time and memory. Blood's package permissions grant no file or network access by default. Acts only through allowed operations |
| 3. Full Blood tool | A larger Blood program that draws its own content | A view of a part under load | Goes through build, tests and permission like any other code |

Tools at every level use the language Claude uses for the rest of the project, so a good tool can grow into an engine or a feature. Compiling makes level 2 slightly slower to appear than a script would be: 0.13 to 0.14 s to rebuild a tiny module on Linux, and longer for the first build.

Blood's package permissions are a compile-time check, not a sandbox. The process limits in [11](11-security-and-permissions.md) still apply.

Blood's `ui` draws in one process, so level 3 tools appear through the same route as previews.

Panels are saved in `.hemoglobin/panels/` and can be promoted for use in other projects.

## Known UI limits to design around

Blood's canvas holds 256 strokes and 128 triangles per canvas, with a separate triangle route for more, and 1,024 image slots (**Documented**). Dense charts need batching or an image. Linux has no screen reader support yet.
