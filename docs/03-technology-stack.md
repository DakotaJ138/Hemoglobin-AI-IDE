# 03. Technology stack

**Policy: write in Blood what makes Hemoglobin different. Reuse everything else.**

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
| Tool scripts | Blood `lua` | Sandboxed, with step limits | Step limit **Verified** |
| Text and code display | `md`, `syntax`, `tree_sitter`, `diff`, `mermaid`, `math.tex` | Already in Blood | **Documented** |
| Language help | `blood lsp` | Ships with Blood | **Documented** |
| Logs and measurement | `log`, `metrics`, `otel` | Already in Blood | **Documented** |
| Secrets, only for API keys | `blood-credentials` over Windows Credential Manager | Blood's `ui.desktop` has no Windows credential store | **Documented**, read not run |

## What Blood does not provide

| Gap | Plan | Candidates |
|---|---|---|
| 3D physics | Community package first, C library second | `blood-physics` (Windows in its CI), `bbox3d`; Box3D and Jolt (both MIT) |
| 3D scene rendering | Integrate an engine | `SANG` (MIT, says it runs on Windows with Direct3D 12) |
| CAD | Separate engine process | `garnet` (Apache-2.0, Linux or WSL build), Manifold (Apache-2.0), Open CASCADE (LGPL-2.1) |
| Model files | Community package | `blood-gltf` (MIT) |
| Embedded web page | WebView2 through a C layer | `Artery` shows one way to do it on Windows (MIT) |
| Microphone and speech | After the MVP | whisper.cpp (MIT), `bloodtype` (Apache-2.0) as a reference |
| Windows sandbox | Build in layers | See [11](11-security-and-permissions.md) |
| Shared memory on Windows | Small C layer | Blood's shared mapping returns "not supported" there |

Versions, licenses and findings are in the [ecosystem survey](blood-ecosystem.md).

## Alternatives rejected

| Option | Why not |
|---|---|
| Fork VS Code or another editor | Fixed idea of what a workspace is; almost none of it in Blood |
| Electron or Tauri with a web interface | Faster to start and mature on Windows, but moves the main product out of Blood. Remains a fallback |
| Call the Claude API directly first | We would rebuild the agent loop, tools and context handling, and could not offer subscription sign-in |
| Fork `Baude`, the closest existing app | Real overlap (a Blood desktop app for Claude Code), but it is a chat client and its docs say there is no Windows app. Study it; do not inherit it |
| Python or TypeScript Agent SDK as a helper | Works, but ships a second runtime. This is the fallback if the Blood port disappoints |
| Compile every workspace change as Blood code | Slower and riskier than changing data |

## Rules for outside packages

1. Pin an exact commit in `package.lock`.
2. Check the license and read the code before use.
3. Wrap it behind a Hemoglobin interface.
4. Put C or C++ engines in their own process.
5. Record the choice in the project's decisions.
