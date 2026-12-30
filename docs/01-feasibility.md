# 01. Feasibility

**Verdict: feasible as a staged project. Early Windows tests passed; some checks remain.** The core experience can be built from parts that exist. The broad vision (CAD, 3D, voice, many engines) is reachable through Blood packages, added one at a time.

## Requirement by requirement

| Requirement | Feasible? | Basis |
|---|---|---|
| Workspace that rearranges without restart | Yes | **Verified** on Linux: layout changed at runtime, app state and buttons survived, 0.2 ms to decode and lay out a small tree |
| Interrupt Claude and redirect it | Yes | **Verified** with Claude Code 2.1.358 against a stand-in API: turn ended 11 ms after the request, same session took the new instruction |
| Stop running processes cleanly | Yes | **Verified** on Linux: whole process tree gone in 7.5 ms. On Windows, 5 of 5 stops took 3 to 19 ms with nothing left running |
| User connects their own Claude account | Yes, with rules | **Documented**: allowed through unmodified Claude Code or an API key. We may not build our own Claude.ai login |
| Native desktop UI in Blood | Yes; Windows needs longer testing | **Verified** on Linux (software GPU) and in a real window on Windows for short runs |
| Fast rebuild for live preview | Yes for small modules | **Verified** on Linux: 0.13 to 0.14 s after the first build of a tiny module. Larger projects are an **Assumption** |
| Runtime-made tools, written in Blood | Yes | **Verified** in part: a small Blood module rebuilds in 0.13 to 0.14 s on Linux. Running it as a live panel is design |
| Live 3D, game engines, physics, CAD | Yes, in stages | Not in Blood's own packages. Community Blood projects exist for each, none run here. Deep CAD and engineering simulation will take longest |
| Voice, audio and video input | Later | Not in Blood's own packages. Community projects have speech recognition and Windows microphone code in Blood, not run here |
| Strong sandbox on Windows | Partly | Claude Code's command sandbox does not support native Windows (**Documented**). We need our own layers |

## What could stop it

| Risk | Likelihood | Effect | Response |
|---|---|---|---|
| Blood's UI is unstable on Windows | Lower after first tests | High | Finish the long-run checks in [Phase 0](13-roadmap.md). Fallbacks are below |
| Blood changes under us | Near certain | Medium | Pin one version and upgrade on purpose. v0.0.19 to v0.0.26 were tagged within a week, and v0.0.27 removes 41 signatures |
| Anthropic's terms or plan limits change | Medium | High | Put Claude behind an adapter; support both sign-in and API key |
| Preview pixels are too slow to share between processes | Medium | Medium | Start with structured scenes, which need no pixel sharing |
| Two Claude sessions cost too much | Medium | Medium | Budgets per task, visible spend, small conversation context |
| Community packages are days old | High | Medium | Pin, review and wrap each one so it can be replaced |

## If Windows problems appear later

Every option stays in Blood, in order of preference:

1. **Pin** the last Blood version whose Windows UI works.
2. **Fix it in our own copy** of the Blood UI package, written in Blood, and report the bug. Blood takes no outside pull requests, so we would carry the fix.
3. **Use Blood's web UI target** for the window. The workspace is data, so another Blood renderer can draw it.
4. **Run the Linux version in WSL2.**

## What not to promise

- That any described software appears instantly. Claude's thinking time and compile time are real. The interface should respond at once and show honest progress.
- That everything hot-reloads. Changes to stored data structures will sometimes need a restart of the *preview*, never of the workspace.
- Production security. Blood's cryptography and TLS are unaudited and its own docs say not to use them in production.
