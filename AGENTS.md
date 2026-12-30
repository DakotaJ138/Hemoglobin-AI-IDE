# Working on Hemoglobin

An AI-first development environment. Claude operates it, the human directs it. Start with `README.md` and the design in `docs/`.

## Think as the operator

Claude does the work; the human asks and gives feedback. Design every tool as functions for Claude: typed inputs with units, measurable results, precise errors, many variations per call, no screen needed. Do not build controls, editors or manual steps for people. Screens are for conversation, results and feedback. Keep Stop, undo and approvals. When porting, leave out everything that served a human operator.

## Blood only

**Everything written here is Blood: application, engines, tools, tests and scripts.** This is the owner's rule and is not negotiable. Do not add C, C++, Python, JavaScript, Lua, PowerShell or shell programs. JSON, Markdown and assets are fine. If Blood cannot do something, stop, record the gap with the exact error or documentation, and ask the owner. Never work around it in another language.

## Use Blood's own knowledge, not memory

Blood is young and changes quickly. Code remembered from training is probably wrong.

1. Load the `blood` skill in `.claude/skills/blood/` before writing or reviewing any `.blood` file, with the references and examples that fit the task.
2. Use `blood guide`, then the docs in Blood's source at tag `v0.0.26`: `docs/guide/`, `docs/style.md`, `docs/invariants.md`, `docs/targets.md`, `docs/windows-bootstrap.md`.
3. Read the package guide for the area: `pkg/ui/AGENTS.md`, `pkg/terminal/AGENTS.md`, `pkg/sql/AGENTS.md`.
4. When this file, the skill and memory disagree about Blood, the skill wins.

The pinned version is **0.0.26**. The compiler, skill and source must always match. Never edit `.claude/skills/blood/`; replace it whole during an upgrade.

## Before calling work done

Run `blood check`, `blood lint` and `blood test` on what changed. Report real results. Separate verified, documented and assumed, as `docs/evidence.md` does.

## Dependencies

Look in Blood's standard library, then Blood's packages, then reviewed community Blood packages. **If a library exists only in another language, rewrite it in Blood in its own folder under `packages/`** and integrate it from there, following `docs/15-blood-libraries.md`. Never link the original. New packages need the owner's approval, a compatible license, and an exact pinned commit. List any code in them that is not Blood.

## This repository is public

No credentials, personal names, computer names or personal paths. `third_party/blood/` is a separate clone and is not committed.

## Save tokens and usage

The owner's permanent rule. Read only what the task needs, search before opening whole files, and load only the skill references that apply. Do not repeat finished checks or start extra agents unasked. Keep output and reports short. Never save by skipping a needed check or guessing.
