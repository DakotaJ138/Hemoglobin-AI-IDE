# Appendix B. Blood ecosystem survey

Read on 30 December 2026. **No community code was run.** Licenses come from each repository's license file. Descriptions are the authors' own claims.

Three community "awesome-blood" lists together hold thousands of entries, though many repeat. We searched them for this project's needs and inspected about 20 repositories. It is a filtered survey, not a complete one.

## Best candidates to reuse

| Project | What it offers | License | Windows | Commit read |
|---|---|---|---|---|
| [claude-agents-sdk-blood](https://github.com/jimmystridh/claude-agents-sdk-blood) | Drive Claude Code: conversations, interrupt, approvals, in-process tools, sessions. Blood 0.0.26 | MIT | Not in its CI | `0e9e613` |
| [blood-physics](https://github.com/R3DIANCE/blood-physics) | 2D and 3D rigid bodies, wheels with suspension, repeatable results. No snapshots yet | MIT | In its CI | `bfb2cde` |
| [bbox3d](https://github.com/Joseluk/bbox3d) | 3D physics based on Box3D, with snapshots and recordings | MIT | Not stated | `16ed1bc` |
| [SANG](https://github.com/96Ems/SANG) | 3D game library: rendering, glTF, audio, text scenes, checks without a window | MIT | Yes, in its CI | `af1f628` |
| [blood-credentials](https://github.com/msalexms/blood-credentials) | Windows Credential Manager and Linux keyring. Blood 0.0.26 | MIT | Supported; CI on Linux | `2653c7a` |
| [garnet](https://github.com/bherbruck/garnet) | Solid modeling with feature history and STEP export | Apache-2.0 | Linux or WSL build | `72a9c51` |
| [blood-gltf](https://github.com/yusakman/blood-gltf) | Read glTF 3D files | MIT | Not stated | `7ec7794` |

### How much of each is really Blood?

Corrected after opening the files. An earlier version counted all C in each repository and overstated it: much was benchmarks, viewers, or a copy of Blood's own `ui`.

| Project | Non-Blood code the library itself needs |
|---|---|
| blood-physics, garnet, blood-gltf, blood-credentials, claude-agents-sdk-blood, Hemaform | None found |
| bloodtype | None in its speech engine `ears`. C for microphone and system access, a few hundred lines per system |
| Moustache | Microphone in Blood. Speech engine is C++ (sherpa-onnx and LiteRT-LM) |
| SANG | C for graphics (900 lines, over the Rust library wgpu-native), sound, gamepads and Ogg Vorbis |
| bitey, Bloody Voxel Engine | SDL3 (C); bitey also wgpu-native |
| bbox3d | Not checked. 11,704 lines of C and headers in the repository |

## Best to learn from

| Project | Lesson | License |
|---|---|---|
| [Artery (VICTOREB13)](https://github.com/VICTOREB13/Artery) | A Windows app with Blood's UI around Chromium or WebView2. The strongest hint that Windows UI can work, on Blood 0.0.23 | MIT |
| [Baude](https://github.com/nassir90/Baude) | The closest product: a Blood desktop app for Claude Code with a separate host process. Its docs say there is no Windows app | MIT |
| [bloodline](https://github.com/xyzleonn/bloodline) | Desktop workspace for several coding agents, on Linux | MIT |
| [bloodtype](https://github.com/leyscore/bloodtype) | Offline dictation on Windows, Mac and Linux. Its speech engine is Blood and is a reuse candidate | Apache-2.0 |
| [Moustache](https://github.com/chillyhtpt/moustache) | Windows dictation. Its microphone code is Blood | MIT |
| [Witness](https://github.com/chris9154/witness) | Speech from text, in Blood | MIT |
| [blood-meshoptimizer](https://github.com/lassenordahl/blood-meshoptimizer) | Mesh simplification | MIT |
| [purgatory](https://github.com/ueberBrot/purgatory) | Agents working in an isolated project copy | ISC |
| [bitey](https://github.com/tinrab/bitey) | Data-driven game engine | MIT |
| [Blood Engine](https://github.com/asde2/blood) | Game engine with an editor, Windows builds | MIT |

## Use with care, or not at all

| Project | Reason |
|---|---|
| [Hemaform](https://github.com/tryingtoaec/hemaform) (CAD) and [Fleam editor](https://github.com/anartz/Blood-Ide) | Not off limits: both are GPL-3.0, the same license as Hemoglobin. Pin and review them like any other package |
| [en0ma/Blood](https://github.com/en0ma/Blood) (3D engine controlled from outside) | Its license grants no right to use or copy |
| [BloodMesh](https://github.com/yadieldanger/bloodmesh) and [Blood-Sim](https://github.com/ajeet-krish/blood-sim) | No license file found, so no permission to reuse. The same goes for [Catory](https://github.com/alaborderie/catory) and [Gibiane Blood](https://github.com/alaborderie/gibiane-blood) (finite elements) and [Farad](https://github.com/OneNoted/blood-farad) (circuits) |

## Outside Blood, for reference only

The [Blood rule](03-technology-stack.md#the-blood-rule) excludes these. They remain useful for comparing results, and as originals for [rewrites](15-blood-libraries.md).

| Project | Latest tag seen | License |
|---|---|---|
| Jolt Physics | v5.7.0 | MIT |
| Box3D | v0.1.0 | MIT |
| Manifold | v4.0.0 | Apache-2.0 |
| Open CASCADE | V8_0_2 | LGPL-2.1 |
| whisper.cpp | v1.9.6 | MIT |

## In Blood's own repository

Most useful: `ui` and its companions, `bsqlite`, `pty`, `vt`, `mcp`, `jsonrpc`, `md`, `syntax`, `tree_sitter`, `diff`, `watch`, `svg`, `math`, `metrics`, `log`, and the programs `apps/bterm`, `apps/bgrep` and `blood lsp`.

`gpu` is a compute library and simulator without a hardware driver, and `git` only reads. Their names suggest more than they provide.
