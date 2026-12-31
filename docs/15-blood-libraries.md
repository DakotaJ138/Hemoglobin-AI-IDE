# 15. Blood libraries

**The owner's rule:** when a library we need exists only in another language, we rewrite it in Blood, in its own folder under `packages/`, and integrate it from there. Every program made with Hemoglobin can then use it. CAD, engineering simulation, voice and everything after them must not depend on outside languages.

## Hemoglobin builds them itself

**Built on 31 December 2026.** When a project needs something that Blood's own packages lack, the worker does this as part of its task:

1. **Look** with `library_find`: in the project, on this computer's shelf, and among the libraries that come with Hemoglobin.
2. **Take** one that fits with `library_use`. It is copied into the project's `packages/`, with its guide.
3. **Build** it in Blood in `packages/NAME` if none fits, doing the work of a known library from another language, but only the parts an AI needs. It may look the original up on the web, after asking.
4. **Keep** it with `library_keep`. Core refuses it unless everything in it is Blood, a document or data, it uses no outside code, it has tests, guide, origin, parity and license, and its tests pass. A changed library needs a new version.

Kept libraries lie in `.hemoglobin/libraries` in the person's home folder, so every later project on that computer can take them. You can also just ask: "Build a library that does what NAME does."

This was tested with a stand-in for Claude. How well Claude writes a large library by itself is still to be seen.

The surprise from checking this: **less needs rewriting than expected.** Blood programmers have already done much of it.

**Rewrite only what an AI needs to compute and develop, and only to replace libraries that are not in Blood.** Leave out viewers, editors, interactive tools, dialogs, language bindings and features that exist to help a person work by hand. The sizes below are therefore upper limits, not amounts to port.

## Already in Blood: adopt, do not rewrite

| Need | Library | License | Outside code in the library itself |
|---|---|---|---|
| Physics, 2D and 3D | `blood-physics` | MIT | None. Its C is only for benchmarks |
| CAD solids and STEP export | `garnet` | Apache-2.0 | None. Its C is in a separate viewer tool |
| Building design and CAD | `Hemaform` | GPL-3.0 | None found |
| 3D model files | `blood-gltf` | MIT | None |
| Mesh simplification | `blood-meshoptimizer` | MIT | None in the library. Some in its test tools |
| Speech to text | `ears`, inside `bloodtype` | Apache-2.0 | None in the engine. Its microphone code is C, about 170 lines per system |
| Microphone on Windows | `platform` part of `Moustache` | MIT | None. It calls Windows from Blood |
| Text to speech | `Witness` | MIT | One small startup file in assembly |
| Claude connection | `claude-agents-sdk-blood` | MIT | None |
| Stored secrets | `blood-credentials` | MIT | None |

These claims come from reading build files and source, not from running them. Each still needs a review and tests on Windows before use. Moustache's own speech engine is **not** Blood: it uses two C++ libraries, so we would take only its microphone part.

Adopted libraries are pinned dependencies listed in [`packages/README.md`](../packages/README.md). If one is abandoned or needs changes, we copy it into `packages/` with its license.

## To rewrite, in recommended order

Sizes are non-blank lines, including comments, in the original's library source.

| # | Folder | Original | Size | License | Why at this point |
|---|---|---|---|---|---|
| 1 | `packages/polygon` | Clipper2: combine, cut and offset 2D shapes | 8,700 | Boost 1.0 | **Done**, 550 lines written new, [tested on Linux](../packages/polygon/PARITY.md). Small, exact, easy to compare. Used by CAD, 2D games and 3D printing |
| 2 | `packages/graphics` | Replace the C and Rust graphics layer that `SANG` uses (wgpu-native) with direct Direct3D 12 calls | Written new. SANG's C part is 900 lines; wgpu itself is far larger and was not measured | SANG is MIT | Draws 3D results to the screen and to images Claude can check |
| 3 | `packages/sparse` | Large equation systems. AMD for ordering, solver written from published methods | AMD 3,700; CSparse, for comparison, 2,400 | AMD is BSD; CSparse is LGPL-2.1+ | Foundation for all engineering simulation |
| 4 | `packages/solid` | Manifold: dependable cutting and joining of 3D meshes | 30,800 | Apache-2.0 | Shaping parts and game worlds, 3D printing, and a second method beside `garnet` |
| 5 | `packages/elements` | Finite elements: stress, heat, vibration. A focused subset guided by MFEM | MFEM's element, mesh and algebra parts are 363,000 | BSD | First real engineering simulation. A subset only |
| 6 | `packages/navigation` | Recast and Detour: characters finding their way | 23,800 | zlib | When a game needs it |

**Dropped: a sketch constraint solver.** It mainly helps people who draw by hand. Claude can compute the coordinates directly. Reconsider only if real projects show a need.

**Later, only when a project needs them:** fluid simulation, more CAD exchange formats, electronics, robotics.

### What we should not rewrite whole

- **Open CASCADE**, the big CAD library, has about 2.5 million lines. Extend `garnet` feature by feature instead, using Open CASCADE to check results.
- **whisper.cpp** is about 119,000 lines with its processor support. Blood's `ears` already covers that need.
- **CalculiX** is about 323,000 lines under GPL. Use it to compare results.

## How each rewrite is done

1. **Check first** that no good Blood version exists. New ones appear almost daily.
2. **List the functions Claude needs** and port only those. Agree the list and license with the owner.
3. **Record the original:** version, commit, license and authors, in `ORIGIN.md`.
4. **Port the tests first,** then the code, one part at a time. Write natural Blood, not C++ with Blood spelling.
5. **Compare results** with the original on the same inputs. The original runs only on a developer's machine and is never shipped or needed to build. Its recorded answers are saved as data, so ordinary tests need Blood alone.
6. **Compile and test** on Windows and Linux, in fast and debug builds.
7. **Measure speed** against the original and publish the numbers, good or bad.
8. **Integrate** through the engine protocol, with a short guide so Claude knows how to use it.

```text
packages/polygon/
├── package.blood
├── README.md        What it does, with examples
├── GUIDE.md         Written for Claude: when and how to use it
├── ORIGIN.md        Where it came from, version, authors
├── LICENSE
├── PARITY.md        Which features match the original, and which do not yet
├── src/
└── tests/
    └── expected/    Recorded answers from the original
```

A library is **ready** only when its tests pass on both systems and `PARITY.md` is honest about what is missing. Numerical libraries also state their error. Simulation results are never described as certified.

## Using them in other software

Each folder is a complete Blood package with its own version. Any project can add one by repository and folder:

```sh
blood pkg add github:DakotaJ138/Hemoglobin-AI-IDE@<tag> --path packages/polygon
```

Hemoglobin lists them automatically in every new project, so Claude looks there before writing something from scratch.

## Licenses decide who can use them

A rewrite made by following the original source is normally a derived work, so the original license and author credits stay with it.

This matters because the goal is libraries for *any* future software. **Anything built with a GPL library must itself be released under the GPL when it is distributed.** So the order above prefers originals with permissive licenses, and writes the solver in `sparse` from published methods, without copying GPL or LGPL code.

**Recommendation:** Hemoglobin stays GPL-3.0, while each library in `packages/` uses a permissive license wherever its original allows. This is the owner's choice. It is not legal advice.

## Honest expectations

- Rewriting code is the quicker half. Proving it correct is the slower half, above all in geometry and simulation, where wrong answers can look right.
- Libraries that others have refined for twenty years will not be matched at once. Each port starts with a useful subset.
- Blood changes quickly, so every library also needs upkeep at each Blood upgrade. That is a reason to grow the list slowly.
- `polygon` proved the method. The next ones start when a project needs them, or when the owner asks.
