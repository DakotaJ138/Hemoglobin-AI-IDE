# 14. Technical limitations and open decisions

## Limits we must design around

| Limit | Consequence | Status |
|---|---|---|
| Blood is early pre-alpha with no compatibility promise before 1.0 | Pin versions; expect upgrade work | **Documented** |
| Windows support is experimental | Finish Phase 0, and repeat its tests at each Blood upgrade | **Documented**. Our short tests passed |
| Moving a panel drops keyboard focus on Windows | Shell restores focus after each switch | **Verified**, with the fix |
| Blood does not accept outside pull requests | We can report bugs, but must work around them ourselves | **Documented** |
| Its ownership checker has gaps; cryptography is unaudited | Not a security argument | **Documented** |
| Hot reload host option is missing on Windows | Swap processes | **Documented** |
| `bsqlite` lacks some SQL and shares files poorly on Windows | One process owns the database | **Documented** |
| No microphone, speech, CAD or 3D scene package in Blood itself | Use community Blood packages or write our own | Package list searched |
| Everything is written in Blood | Gaps are filled by us, so 3D, advanced CAD and simulation take longer than wrapping C++ libraries would. Speech already exists in Blood | Owner's decision |
| Community Blood projects are days or weeks old | Wrap and pin | **Documented** by their dates |
| Claude Code's sandbox does not cover native Windows | Own layers | **Documented** |
| Claude takes time and can be wrong | Honest progress, evidence, undo | General |
| Not all state can move into rebuilt code | Preview restarts are sometimes needed | General |
| Pixels between processes may be costly | Structured scenes first | Unmeasured |

## Decisions made by the project owner

Answered on 30 December 2026.

| # | Question | Decision |
|---|---|---|
| 1 | Which repository holds this? | `Hemoglobin-AI-IDE` on GitHub, created by the owner. It is public |
| 2 | Which platform first? | Windows, with Linux as a build check |
| 3 | May Claude Code be required? | Yes, at least its command line program |
| 4 | May young community Blood packages be used? | Yes, after review, pinned and replaceable |
| 5 | Open source or commercial? | Open source, under GPL-3.0 (the license file in the repository) |
| 6 | Which language? | **Blood, for everything we write. Not negotiable.** Claude uses all of Blood's skills and documentation. See [the rule](03-technology-stack.md#the-blood-rule) |
| 7 | What if a library exists only in another language? | **Rewrite it in Blood** in its own folder under `packages/`, for use by any future software. See [Blood libraries](15-blood-libraries.md) |
| 8 | Who operates the tools? | **Claude. The human asks and gives feedback.** Tools are functions, not controls. This replaces the brief's "manual tools available" principle. Stop, undo and approvals remain, as the human's authority |

**What GPL-3.0 means here.** Anyone may use, change and sell Hemoglobin, but whoever distributes a changed version must share its source under the same license. MIT, ISC and Apache-2.0 packages can be included. GPL projects become usable if their license version is compatible with GPL-3.0. Claude Code stays a separate program that we run and do not include. Projects without a license remain off limits.

### Still open for the owner

**Which license for the libraries in `packages/`?** Recommendation: permissive wherever the original allows, while Hemoglobin itself stays GPL-3.0. Under GPL, any software built with a library would have to be GPL too when distributed. Needed before the first rewrite. See [Blood libraries](15-blood-libraries.md#licenses-decide-who-can-use-them).

## Technical questions that testing will settle

| # | Question | Leaning | Settled by |
|---|---|---|---|
| 7 | Is Blood's Windows UI stable enough? | Yes so far, from short runs | Remaining Phase 0 window checks |
| 8 | Use the community Claude package, adapt it or write our own? | Adapt it in Blood, behind our interface | Phase 0 Claude test, code review |
| 9 | Copy pixels, share textures or embed windows? | Structured scenes, then textures | Phase 0 image test |
| 10 | Does a second Claude session justify its cost? | Yes | Phase 2: compare reply delay and spending with a single session |
| 11 | Which physics package? | `blood-physics` for Windows CI; `bbox3d` if snapshots matter more | Phase 3 trial of both |
| 12 | Restricted accounts, WSL2 or virtual machine for isolation? | Restricted accounts | Phase 4 |
| 13 | Is one engine protocol enough for games and CAD? | Probably, with optional abilities | Phase 6, third engine |
| 14 | Is text search enough for knowledge? | Yes at first | Real use in Phase 4 |

## Outside questions

- **Plan coverage.** How a Claude subscription counts when Hemoglobin drives Claude Code. Confirm with Anthropic's current pages before release.
- **The direct interrupt message.** Seen working, not found in documentation for our kind of use. Watch each Claude Code release.
- **Commercial distribution.** Have the Claude terms and all licenses reviewed before selling or publishing. This document is not legal advice.

## What this study did not do

- Test a Windows window for long periods, on several monitors, or with a person typing.
- Build on Windows with the officially required LLVM installation.
- Run any community project's code. Their entries come from reading.
- Use a real Claude account, or measure real answer times and cost.
- Test Blood's database, multi-window use, networking or a large project.
- Test with users.
