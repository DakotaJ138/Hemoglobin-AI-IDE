# Appendix A. Evidence

Tests ran on 30 December 2026, first in a Linux x86-64 container and then on a Windows x64 laptop. Linux sources are in [`probes/`](probes/); they are test code, not application code. The Python helpers there predate the rule that everything is written in Blood, and will be replaced with Blood versions.

## What was studied

| Item | Version |
|---|---|
| Blood source | `dev` at `1147dfd9`, and tag `v0.0.26` |
| Blood toolchain | 0.0.26 from its GitHub release; checksum matched the one in the repository |
| Claude Code | 2.1.358 |
| Anthropic docs | Legal and compliance page, Agent SDK, CLI, sandboxing and Messages API docs |

## Verified by running on Linux

| # | Test | Result | Limits |
|---|---|---|---|
| 1 | Create, test and run a new Blood program | Passed. First test 1.0 s, run 0.3 s | Tiny program |
| 2 | Rearrange a JSON workspace in a running UI scene ([source](probes/workspace_swap.blood)) | Passed. Positions correct, state and Stop button kept | Simulated window |
| 3 | Same, drawn to images ([source](probes/workspace_render.blood)) | Two correct images. 201 µs to decode and lay out, one run | Three panels, software GPU, excludes drawing |
| 4 | Stream from a child process, stop it from another task ([source](probes/stop_process.blood)) | 18 chunks read, 7.5 ms from stop to finished, no leftover grandchild | One run |
| 5 | Sandboxed Lua endless loop, in the same probe | Stopped at its step limit | Memory limits not tested. No longer part of the design |
| 6 | Rebuild and load a changed library three times ([source](probes/hot_module.blood)) | 0.79 s, 0.14 s, 0.13 s. New behavior each time | Tiny module |
| 7 | Same module for WebAssembly and Windows | WebAssembly file built. Windows intermediate code produced | Neither was run here |
| 8 | Blood's own UI smoke example | Built in 11 s, correct image, one missing icon | Software GPU |
| 9 | Interrupt Claude Code mid-answer, then redirect ([source](probes/claude_interrupt.py)) | Acknowledged in 7 ms, ended in 11 ms, new instruction answered in the same session | Stand-in API, no real model, one run |

Two early versions of test 2 and one of test 4 were refused by the Blood compiler and corrected. Blood's skill and compiler messages were enough to fix them.

## Windows results

Blood 0.0.26 on one x64 laptop, one monitor at 150% scaling.

| Test | Result |
|---|---|
| Create, test, build and run a new program | Passed |
| Swap the workspace layout, and draw it to images | Passed |
| Blood's own UI example in a real window | Passed |
| Our window: open, draw, type, resize, close | Passed, with simulated input |
| State kept across a layout switch | Passed. Keyboard focus was lost, then fixed by restoring it |
| Layout switch time | Typically 0.5 ms, worst 1.5 ms, over 236 switches. Excludes waiting for the screen to refresh |
| Stop a process and its children | 5 of 5, in 3 to 19 ms, none left |
| Interrupt Claude Code, then redirect | 20 of 20 on version 2.1.92 and 20 of 20 on 2.1.358, then 5 of 5 on each with a Blood test program |
| Claude Code tool use, approval allowed, approval refused, resuming a closed session | Each 5 of 5 on both versions |
| Long run | 25 minutes, almost 6,000 layout switches. Memory and handles levelled off. No leak found |
| Official LLVM install | Works. Blood finds it by itself |

Claude tests used a stand-in API, with no account and no real model. The first window tests used borrowed compiler tools, before LLVM was installed.

In this round nothing was found that Blood could not do. Its error messages usually named the fix. Adding packages and finding function names were the weak spots.

**Left for real use:** real keyboard, dragging and snapping, second monitor, sleep and wake. **Left for the phase that needs them:** preview swapping, 1080p images, database crash recovery, a real Claude account.

## Documented, not run

- Windows status, tools and limits: `docs/targets.md`, `docs/windows-bootstrap.md`, `pkg/ui/AGENTS.md`
- Windows pixel upload route: seen in `pkg/ui` source and tests
- Database, multi-window, terminal, MCP and web UI features: package docs
- Claude sign-in rules: [Legal and compliance](https://code.claude.com/docs/en/legal-and-compliance)
- Claude Code messages during tool calls, approvals, budgets: its docs
- Every community project: [survey](blood-ecosystem.md)

## Assumptions to test

| Assumption | Where tested |
|---|---|
| Short Windows results hold for long sessions and other monitors | Phase 0 |
| A short conversation session answers quickly enough while a worker runs | Phase 0, then Phase 2 |
| Process swap feels immediate for real projects | Phase 0, then Phase 3 |
| Claude makes good layouts from operations and schemas | Phase 1 |
| Structured scenes suffice for a pleasant 2D game | Phase 3 |
| People who do not program can direct the whole process | MVP user test |
| Spending is acceptable with two sessions | Phase 2 |

## About gaps

"Not in Blood" means a search of the 0.0.26 packages and docs found nothing. That is good evidence, not proof.

## Phase 1 results

Run on 30 December 2026 with the real Claude Code and a stand-in for Anthropic's API, written in Blood. No Claude account was used.

| Check | Linux | Windows |
|---|---|---|
| Ask for notes on the left: Claude calls the function and the layout changes | Passed | Passed, also typed into the real window with simulated input |
| A refused change tells Claude why | Passed | Passed |
| End the window's process: layout, conversation and unsent words return | Passed | Passed, also in the real window |
| Stop a reply, then go on talking | Passed, about 25 ms | Passed |
| Undo, and restart with the same conversation | Passed | Passed |
| End the program 12 times while it writes the event log | No event lost | No event lost |

The tests are `tests/journey` and `tests/crash`. **Known on Windows:** starting by double-click also shows a console window, and the word on the Undo button sits slightly high.

**First use with a real account** (Windows, 30 December 2026, Claude Sonnet 4.6): three messages, answered in 6.0, 4.9 and 2.2 seconds, one layout change, no errors. Tokens: 2,175 new input, 7,253 from the cache, 457 output. Claude wrongly said the person could type in a text panel, which led to panels made on request.

## Phase 2 results

Run on 30 December 2026 with the real Claude Code and the same stand-in. No Claude account was used.

| Check | Linux | Windows |
|---|---|---|
| 20 interruptions at random moments: Stop, asking to pause, changing the task, and killing Core. No file lost, no task called done before all its files were there | Passed 3 of 3 runs, about 40 s each | Passed 2 of 2 runs, about 50 s each, after two fixes |
| A panel is written with a mistake, refused by the compiler, corrected, built and shown | Passed | Passed. The first panel was running 4.3 s after the request, the second 2.4 s |
| Draw in a whiteboard and type in a notepad that were made this way; Claude gets a picture | Passed in a real window with simulated input | Passed in a real window with simulated input |
| A risky command is asked about, refused, and the worker accepts that | Passed | Passed |
| Going back restores changed, new and deleted files | Passed | Passed |

On Windows, killing Core during a task left no Claude Code, panel or window process behind, and the next start said the task was interrupted.

**Found and fixed there:** if Core was killed just after a worker started, Claude Code hadn't saved that session yet, and the task stopped without a reason. It now goes on in a new session with the same goal and files. The test itself could also hang by speaking during a turn.

**Known:** on Linux, killing Core by force can leave an idle Claude Code process behind.

## Phase 3 results

Run on 30 December 2026 with the real Claude Code, the stand-in and the car in `examples/car`. No Claude account was used.

| Check | Linux | Windows |
|---|---|---|
| A worker writes a game, shows it, measures two spring settings and passes its check | Passed | Not run yet |
| "Too bouncy" after lifting the car: Claude hears "lifted the car 4.5 m and dropped it", and tries softer springs while it runs | Passed in a real window with simulated input | Not run yet |
| A version that doesn't build leaves the last good one running; the next good one goes on from its state | Passed | Not run yet |
| Time in the game runs like real time | 29 s in the game in 28.4 s, drawing on the processor | Not run yet |
| A graph follows the force on the springs | Passed | Not run yet |
| A preference is saved and is known to a later session (31 December) | Passed | Not run yet |
| A picture given by the user reaches Claude with the next message (31 December) | Passed with the stand-in | Not run yet |
| Pasting pictures and files, choosing a file | Blood doesn't support this on Linux; text pasting passed | Not run yet |
| The car becomes a program of its own, is grabbed, dropped and driven, and saves its state (31 December) | Passed in a real window with simulated input | Not run yet |
