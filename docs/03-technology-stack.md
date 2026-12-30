# 03. Technology stack

## The Blood rule

**Everything we write is Blood.** No C, C++, Python, JavaScript or Lua in this repository, including tests and scripts. Set by the project owner and not negotiable.

1. **Use Blood's own knowledge.** Claude works with the full Blood skill, its references and examples, the `AGENTS.md` files and `blood guide`, all from the same version as the compiler. When memory and the skill disagree, the skill wins.
2. **Look in this order:** Blood's standard library, Blood's own packages, a reviewed community Blood package, then write it ourselves in Blood.
3. **Call Windows directly from Blood.** Blood can declare and call system functions itself, as its own standard library does, so our Windows layer needs no C.
4. **Check it automatically.** The build fails if a source file in another language appears. Data formats such as JSON and Markdown are fine.
5. **Never work around a gap quietly.** Record it and bring it to the owner.

### What is still not Blood

These are outside programs or parts of Blood itself, not code we write:

| Piece | Why it is there | Can it go? |
|---|---|---|
| Claude Code | Anthropic's program. The permitted way to use a Claude subscription | Only by using API keys instead, with a client written in Blood |
| `git` | Blood's `git` package only reads | Later, if we write the missing parts in Blood |
| Clang, LLD, Windows SDK | Blood's compiler needs them | No |
| C code inside Blood's packages, including the Windows part of `ui` | Written by the Blood project | No, short of replacing their work |
| Windows itself, including WebView2 for web pages | Part of the system | WebView2 is used only when previewing web projects |

| C inside community packages, usually for graphics or sound | Written by their authors. Amounts are in the [survey](blood-ecosystem.md#how-much-of-each-is-really-blood) | Often. **The owner decides** whether to allow it; see [open decisions](14-limitations-and-open-decisions.md#still-open-for-the-owner) |

**Exceptions we have made in our own code: none.** Any new entry needs the owner's decision.

## Core choices

| Need | Choice | Why | Status |
|---|---|---|---|
| Language | Blood **0.0.26**, pinned | Latest release at study time | **Verified** on Linux |
| Compiler backend on Windows | Clang 16+, `lld-link`, VS C++ Build Tools, Windows SDK | Blood requires them | **Documented** |
| Window and interface | Blood `ui`, `ui.app`, `ui.kit` | Native GPU drawing, keyed state, multi-window, accessibility | **Verified** headless on Linux |
| Claude | Unmodified Claude Code, driven as a child process | Allowed sign-in route, full agent tools, no need for Blood's unaudited TLS | **Verified** protocol on Linux |
| Claude adapter | Start from `claude-agents-sdk-blood` | MIT Blood port of Anthropic's Python SDK, with interrupt, approvals and in-process tools | **Documented**, read not run |
| Local database | Blood `bsqlite` | SQLite-compatible, full-text search | **Documented**. Only core opens it, because Windows file sharing is limited |
| Version control | System `git` | Blood's `git` package is read-only | **Documented** |
| Child processes and terminal | `std.sys`, `pty`, `vt`, `ui.terminal` | Streaming, cancellation, Windows ConPTY support | Streaming and stop **Verified** on Linux |
| Runtime tools | Small Blood programs in their own process | One language for everything; quick rebuilds | Quick rebuild **Verified** on Linux |
| Text and code display | `md`, `syntax`, `tree_sitter`, `diff`, `mermaid`, `math.tex` | Already in Blood | **Documented** |
| Language help | `blood lsp` | Ships with Blood | **Documented** |
| Logs and measurement | `log`, `metrics`, `otel` | Already in Blood | **Documented** |
| Secrets, only for API keys | `blood-credentials` over Windows Credential Manager | Blood's `ui.desktop` has no Windows credential store | **Documented**, read not run |

## What Blood does not provide

| Gap | Plan | Candidates |
|---|---|---|
| 3D physics | Community Blood package | `blood-physics` (Windows in its CI), `bbox3d` |
| 3D scene rendering | Integrate an engine | `SANG` (MIT, says it runs on Windows with Direct3D 12) |
| CAD | Separate engine process | `garnet` (Apache-2.0, Linux or WSL build), `Hemaform` (GPL-3.0) |
| Model files | Community package | `blood-gltf` (MIT) |
| Embedded web page | WebView2, called from Blood | `Artery` (MIT) shows a Blood app hosting it. Calling it with no C is an **Assumption** |
| Microphone and speech | After the MVP | `bloodtype` (Apache-2.0), a Blood dictation app that runs on Windows |
| Windows sandbox | Build in layers | See [11](11-security-and-permissions.md) |
| Shared memory on Windows | Call the Windows functions from Blood | Blood's own shared mapping returns "not supported" there. Untested |

Versions, licenses and findings are in the [ecosystem survey](blood-ecosystem.md).

## Alternatives rejected

| Option | Why not |
|---|---|
| Fork VS Code or another editor | Fixed idea of what a workspace is; almost none of it in Blood |
| Electron or Tauri with a web interface | Breaks the Blood rule |
| Call the Claude API directly first | We would rebuild the agent loop, tools and context handling, and could not offer subscription sign-in |
| Fork `Baude`, the closest existing app | Real overlap (a Blood desktop app for Claude Code), but it is a chat client and its docs say there is no Windows app. Study it; do not inherit it |
| Anthropic's Python or TypeScript SDK | Breaks the Blood rule. If the Blood port disappoints, we write our own adapter in Blood |
| Lua for tool scripts | Blood's Lua package is sandboxed and worked in a test, but it would make Claude switch languages |
| C or C++ libraries such as Jolt, Open CASCADE and whisper.cpp | Break the Blood rule. Useful as references for how to solve a problem |
| Compile every workspace change as Blood code | Slower and riskier than changing data |

## Rules for outside packages

1. Pin an exact commit in `package.lock`.
2. Check the license and read the code before use.
3. Wrap it behind a Hemoglobin interface.
4. Prefer packages that are Blood throughout. Note any C they contain.
5. Record the choice in the project's decisions.
