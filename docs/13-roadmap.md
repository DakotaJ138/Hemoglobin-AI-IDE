# 13. Phased roadmap

Each phase ends with something usable and a clear pass or fail. There are no dates, because the pace depends on Phase 0 and on Blood itself.

## Phase 0: Prove the ground

Small throwaway tests **on the actual Windows computer**.

| Test | Pass |
|---|---|
| Install Blood 0.0.26, build and run a program | Works from the documented steps |
| Open a real `ui` window: text input, resize, high-DPI, two monitors, sleep and wake | Stable for one hour |
| Swap workspace layouts live, as in our Linux probe | Under 100 ms on screen, state kept |
| Drive Claude Code: stream, tool call, approval, interrupt, resume | Each works 20 of 20 times |
| Stop a process tree | Nothing left running |
| Rebuild and swap a preview process | State survives |
| Send 1080p images to a panel | Measure speed for shared memory and textures |
| Event database: crash during writing | No finished event lost |

**Passed on 30 December 2026** ([details](evidence.md#windows-results)). Window, layout switching, process control, official compiler setup, and Claude Code interrupt, tool use, approvals and resume all work on Windows. Preview swapping and 1080p images move to the phases that need them, the database crash test moves to Phase 1, and longer window checks move to real use.

**Gate:** window and Claude tests must pass. If the window fails, choose an [option that stays in Blood](01-feasibility.md#if-windows-problems-appear-later) before continuing.

## Phase 1: Talk and reshape

Core, shell, event log, conversation session, layout operations, undo, saved layouts.
**Gate:** the user reshapes the workspace by conversation, and a killed shell returns unchanged.

**Built on 30 December 2026** ([details](evidence.md#phase-1-results)). The automated gate passed on Linux and Windows. The owner then used it with a real Claude account. Left for later: other windows, `visible` rules and `style` for one panel.

## Phase 2: Work you can interrupt

Worker, tasks, evidence, Stop, pause and redirect, checkpoints, permissions, code, diff and log panels.
**Gate:** 20 interruptions at random moments lose no work and create no false completion.

**Built on 30 December 2026** ([details](evidence.md#phase-2-results)), with panels that Claude makes on request, brought forward from Phase 3. Left for later: changing the order of waiting tasks, limits on memory and processes, more than one worker.

## Phase 3: Live preview (MVP complete)

`scene2d`, physics, metrics, force view, live values, knowledge records, input of images and files, installer.
**Gate:** the [MVP demonstration](12-mvp.md) passes.

**First half built on 30 December 2026** ([details](evidence.md#phase-3-results)): the product runs in the window, can be handled, is updated as it is built, can be tuned and measured. It uses [one simple way for every product](08-live-preview.md#what-is-built) instead of a separate `scene2d` engine. Metrics and force views are panels made on request.

**Second half built on 31 December 2026**, tested on Linux only: knowledge records, input of images and files, products as programs of their own. Left: the [Windows check](windows-check.md) and the installer. A physics library comes when a product needs one.

## Phase 4: Daily use

Use Hemoglobin to build Hemoglobin. Web preview, several workers in separate worktrees, full Blood tools, API-key route, stronger Windows isolation, Blood upgrade process proven once.
**Gate:** a week of real development inside it, without returning to another editor for basic needs.

## Phase 5: Voice and richer input

Push-to-talk with local speech recognition, interruption by voice, audio and video files.
**Gate:** the MVP demonstration works by voice.

## Phase 6: Engines

3D scenes, 3D physics, then CAD. Shared images or textures. Engine protocol version 1 becomes stable. Developer guide for engines.
**Gate:** Claude finds and fixes a fault in each of three different engines through the same protocol.

## Phase 7: Open platform

Shared tools, layouts and engines with review and signing; macOS and Linux releases; collaboration.
**Gate:** someone outside the project publishes an engine using only the documentation.

## Libraries, beside the phases

Rewrites follow the order in [Blood libraries](15-blood-libraries.md) and do not hold up Phases 1 to 3.

| When | Library |
|---|---|
| Beside Phases 1 to 3 | `polygon`, as the pilot |
| Before Phase 5 | Bring in `ears` and the microphone code |
| Before Phase 6 | `graphics`, `sparse`, `solid` |
| During Phase 6 | `elements`, and `navigation` if a game needs it |

## Order of value

Phases 1 to 3 carry the original idea. If resources shrink, stop after Phase 4 with a strong 2D and app-building tool, and do not start Phase 6 half-supported.
