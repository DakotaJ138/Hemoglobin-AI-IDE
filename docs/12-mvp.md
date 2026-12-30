# 12. MVP definition

**One sentence:** on Windows, talk with Claude while it builds a small driving game in Blood, change your mind mid-work, and reshape the workspace by asking.

The game is a 2D vehicle on hilly terrain. It is small, visual, easy to judge without programming, and contains both examples from the brief.

## The demonstration

| # | The user says or does | What must be seen |
|---|---|---|
| 1 | Opens Hemoglobin and signs in through Claude Code | A nearly empty workspace centered on the conversation |
| 2 | "Make a little game where a car drives over hills." | Tasks appear; files change; a real build runs; the game becomes playable |
| 3 | "Put the game across the top, our conversation underneath, and show performance on the right whenever I'm testing." | The layout changes while Claude keeps building. Metrics appear when a test starts and leave when it ends |
| 4 | While terrain work is active: "Stop working on the terrain. The suspension isn't right. Show me the forces on each wheel and fix that." | Terrain becomes *paused*. A live force view opens. A suspension task starts |
| 5 | "Softer. It should float." | Claude changes live values, then saves them to source. The preview does not restart for live values |
| 6 | Grabs the car, lifts it and lets go: "It should land like that, but settle faster." | The car follows the hand and drops naturally. Claude knows what was done and adjusts the damping |
| 7 | Drops in a sketch of a hill shape | It is stored with the project and used |
| 8 | "Actually, go back to how it handled before." | A real earlier checkpoint returns |
| 9 | Closes and reopens, then asks "Where were we?" | Correct goals, decisions, paused terrain and layout, from project files |

## Pass conditions

| Measure | Target |
|---|---|
| Message appears after Enter | Under 100 ms, whatever else is running |
| Stop button to all work halted | Under 2 s, 20 of 20 tries |
| Conversation reply begins during a build | Under 5 s for 9 of 10 tries, network permitting |
| Layout change on screen after Claude's operation | Under 100 ms |
| Interface smoothness during a build | No freeze over 100 ms |
| Response to grabbing or driving | Under 50 ms, even while Claude works |
| Steps 1 to 9 on a clean Windows computer | Three runs in a row, with no manual repair |
| False "completed" states | Zero in the recorded history |
| Core or shell killed mid-task | Work recovers, nothing falsely marked done |
| Manual work needed from the person | None: no code, values, files or layout changed by hand |
| Someone who does not program completes it | At least 3 of 5 people |

These targets are our **choices**, not measurements. Adjust them after Phase 0.

## Included

- Shell and Core as separate processes, on Windows x64
- One conversation session and one worker
- Layout operations, undo, named layouts, two windows
- A small set of [panel kinds](06-dynamic-interface.md#panel-kinds), and new tools at level 1 and simple level 2
- `scene2d` engine with a physics package, live values, step and restart
- Every part written in Blood, and the game too
- Task states with evidence, pause, redirect, resume
- Git checkpoints, knowledge records, search
- Permissions, job limits, spending estimate
- Text, image and file input, and handling the running result directly
- Code and changes shown on request, for reading
- No manual editing tools. Every step of the demonstration is done by asking

## Left out, on purpose

Voice, web and 3D previews, CAD, several workers at once, compiled custom tools, API-key route, strong sandbox, plugin store, team features, macOS and Linux releases. The [roadmap](13-roadmap.md) covers them.

Linux keeps building throughout, because Blood is better proven there and it helps tell our bugs from platform bugs.

## If something must be cut

Cut in this order: second window, level 2 tools, sketches, search quality. **Never cut** interruption, live reshaping, honest status or recovery. Without those it becomes a code editor with a chat panel.
