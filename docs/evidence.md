# Appendix A. Evidence

All tests ran on 30 December 2026 in a Linux x86-64 container. **None ran on Windows.** Sources are in [`probes/`](probes/); they are test code, not application code.

## What was studied

| Item | Version |
|---|---|
| Blood source | `dev` at `1147dfd9`, and tag `v0.0.26` |
| Blood toolchain | 0.0.26 from its GitHub release; checksum matched the one in the repository |
| Claude Code | 2.1.358 |
| Anthropic docs | Legal and compliance page, Agent SDK, CLI, sandboxing and Messages API docs |

## Verified by running

| # | Test | Result | Limits |
|---|---|---|---|
| 1 | Create, test and run a new Blood program | Passed. First test 1.0 s, run 0.3 s | Tiny program |
| 2 | Rearrange a JSON workspace in a running UI scene ([source](probes/workspace_swap.blood)) | Passed. Positions correct, state and Stop button kept | Simulated window |
| 3 | Same, drawn to images ([source](probes/workspace_render.blood)) | Two correct images. 201 µs to decode and lay out, one run | Three panels, software GPU, excludes drawing |
| 4 | Stream from a child process, stop it from another task ([source](probes/stop_process.blood)) | 18 chunks read, 7.5 ms from stop to finished, no leftover grandchild | One run |
| 5 | Sandboxed Lua endless loop, in the same probe | Stopped at its step limit | Memory limits not tested |
| 6 | Rebuild and load a changed library three times ([source](probes/hot_module.blood)) | 0.79 s, 0.14 s, 0.13 s. New behavior each time | Tiny module |
| 7 | Same module for WebAssembly and Windows | WebAssembly file built. Windows intermediate code produced | Neither was run |
| 8 | Blood's own UI smoke example | Built in 11 s, correct image, one missing icon | Software GPU |
| 9 | Interrupt Claude Code mid-answer, then redirect ([source](probes/claude_interrupt.py)) | Acknowledged in 7 ms, ended in 11 ms, new instruction answered in the same session | Stand-in API, no real model, one run |

Two early versions of test 2 and one of test 4 were refused by the Blood compiler and corrected. Blood's skill and compiler messages were enough to fix them.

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
| Linux UI results carry over to Windows | Phase 0 |
| A short conversation session answers quickly enough while a worker runs | Phase 0, then Phase 2 |
| Process swap feels immediate for real projects | Phase 0, then Phase 3 |
| Claude makes good layouts from operations and schemas | Phase 1 |
| Structured scenes suffice for a pleasant 2D game | Phase 3 |
| People who do not program can direct the whole process | MVP user test |
| Spending is acceptable with two sessions | Phase 2 |

## About gaps

"Not in Blood" means a search of the 0.0.26 packages and docs found nothing. That is good evidence, not proof.
