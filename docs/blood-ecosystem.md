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

Lines counted in each repository's source files, including tests, build tools and copied code. "Mostly" does not say whether the rest is needed at run time.

| Project | Blood | Other code |
|---|---|---|
| blood-credentials | 1,604 | None |
| blood-gltf | 1,464 | None |
| Hemaform | 143,956 | 54 JavaScript, 481 shell. No C |
| claude-agents-sdk-blood | 20,038 | Small Python and shell scripts. No C |
| blood-physics | 20,102 | 574 C, 756 Python |
| garnet | 84,573 | 783 C and headers; 17,822 Python; 1,608 JavaScript |
| bbox3d | 51,845 | 11,704 C and headers |
| SANG | 306,821 | 55,940 C and headers; 18,881 Objective-C |
| bloodtype | 81,822 | 37,360 C and headers; 24,801 Objective-C |

The first five fit the [Blood rule](03-technology-stack.md#the-blood-rule) best. For the others, find out what the C does before adopting them.

## Best to learn from

| Project | Lesson | License |
|---|---|---|
| [Artery (VICTOREB13)](https://github.com/VICTOREB13/Artery) | A Windows app with Blood's UI around Chromium or WebView2. The strongest hint that Windows UI can work, on Blood 0.0.23 | MIT |
| [Baude](https://github.com/nassir90/Baude) | The closest product: a Blood desktop app for Claude Code with a separate host process. Its docs say there is no Windows app | MIT |
| [bloodline](https://github.com/xyzleonn/bloodline) | Desktop workspace for several coding agents, on Linux | MIT |
| [bloodtype](https://github.com/leyscore/bloodtype) | Offline dictation on Windows, Mac and Linux | Apache-2.0 |
| [purgatory](https://github.com/ueberBrot/purgatory) | Agents working in an isolated project copy | ISC |
| [bitey](https://github.com/tinrab/bitey) | Data-driven game engine | MIT |
| [Blood Engine](https://github.com/asde2/blood) | Game engine with an editor, Windows builds | MIT |

## Use with care, or not at all

| Project | Reason |
|---|---|
| [Hemaform](https://github.com/tryingtoaec/hemaform) (CAD) and [Fleam editor](https://github.com/anartz/Blood-Ide) | Not off limits: both are GPL-3.0, the same license as Hemoglobin. Pin and review them like any other package |
| [en0ma/Blood](https://github.com/en0ma/Blood) (3D engine controlled from outside) | Its license grants no right to use or copy |
| [BloodMesh](https://github.com/yadieldanger/bloodmesh) and [Blood-Sim](https://github.com/ajeet-krish/blood-sim) | No license file found, so no permission to reuse |

## Outside Blood, for reference only

The [Blood rule](03-technology-stack.md#the-blood-rule) excludes these. They remain useful for comparing results and learning methods.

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
