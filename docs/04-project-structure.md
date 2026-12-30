# 04. Project directory structure

```text
Hemoglobin-AI-IDE/
├── README.md
├── AGENTS.md                  Rules for Claude working on this repository
├── CLAUDE.md                  One line: @AGENTS.md
├── .claude/skills/blood/      Blood's own skill, same version as the compiler
├── workspace.blood            Lists the packages below
├── package.lock               Exact dependency versions
├── apps/
│   ├── core/                  Main program: starts and owns everything
│   └── shell/                 The window
├── packages/                  Libraries in Blood, for any program (see 15)
│   ├── polygon/
│   └── ...                    One folder per library
├── modules/                   Parts of Hemoglobin itself
│   ├── protocol/              Message types shared by all processes
│   ├── events/                Event log
│   ├── tasks/                 Queue, states, checkpoints
│   ├── agents/                Claude adapter (Claude Code, later API key)
│   ├── workspace/             Layout document, operations, undo
│   ├── widgets/               Panel kinds: conversation, preview, metrics, ...
│   ├── tools/                 Tools offered to Claude
│   ├── policy/                Permissions and approvals
│   ├── runs/                  Builds, tests, commands
│   ├── engine/                Engine protocol and host
│   ├── knowledge/             Project records and search
│   └── platform/              Windows, macOS and Linux system calls, in Blood
├── engines/
│   ├── scene2d/               MVP engine
│   └── ...                    One folder per engine
├── schemas/                   JSON Schemas for layouts, tools, engine messages
├── templates/                 Starting points for user projects
├── skills/                    Skills shipped with Hemoglobin
├── tests/                     Cross-process, replay and Windows tests
├── tools/                     Update and packaging scripts
├── docs/                      This design, then living documentation
└── third_party/
    └── blood/                 Blood source, pinned and never edited
```

`package.blood` files sit inside each folder of `packages/` and `modules/`. `packages/` never depends on `modules/`, so any program can use a library without Hemoglobin. All source is Blood, including `tools/` and `tests/`. The only other files are data, documentation and assets.

## A user's project

```text
my-game/
├── ...source files...
├── AGENTS.md                  Written for Claude, by `blood new` for Blood projects
└── .hemoglobin/
    ├── project.json           Name, engines, build and test commands
    ├── knowledge/             Goals, decisions, defects (shared through git)
    ├── layouts/               Saved workspaces (shared)
    ├── tools/                 Tools Claude built for this project (shared)
    └── local/                 Event database, caches, large logs (ignored by git)
```

## Importing Blood and its skills

Blood's repository was cloned and studied for this design. Its original structure was not changed. To place it on the Windows development computer:

```powershell
git clone -c core.autocrlf=false -c core.eol=lf -c core.symlinks=false https://github.com/anomalyco/blood.git
```

Those settings follow Blood's Windows instructions. In the Hemoglobin repository it becomes a **git submodule at the release tag**, for reading only. Programs compile with the installed toolchain, not with this copy.

| Import | From | Use |
|---|---|---|
| Blood skill | `skills/blood/` (`SKILL.md`, references, examples) | Installed as a project skill, so Claude writes current Blood instead of guessing |
| Agent rules | `AGENTS.md`, plus those in `pkg/ui`, `pkg/ui/linux`, `pkg/terminal`, `pkg/sql`, `compiler/llvm` | Read when working in that area |
| Guides | `docs/guide/`, `docs/style.md`, `docs/targets.md`, `docs/windows-bootstrap.md` | Reference |
| Code to learn from | `apps/bterm`, `apps/bgrep`, `examples/llm-gateway`, `pkg/ui` examples | Patterns |

The skill also ships inside the toolchain. **Always use the skill from the same version as the compiler.** Blood changes quickly enough that a newer skill can teach syntax the pinned compiler refuses.

## Updating Blood

Never automatic. On a branch:

1. Read the release notes and signature changes.
2. Install the new toolchain beside the old one. On Windows this means `install.ps1 -Version X.Y.Z -InstallRoot ...`, since `blood toolchain install` is not available there.
3. Run `blood toolchain use X.Y.Z`, then `blood pkg update`.
4. Preview `blood rewrite --to X.Y.Z`, then add `--apply`.
5. Move the submodule and skill to the same tag.
6. Run every check, including Windows.
7. Record the result, then merge.

The project should have one Blood program, `tools/update-blood`, that does these steps and stops at the first failure.
