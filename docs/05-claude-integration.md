# 05. Claude integration strategy

## Signing in

Anthropic's published terms (read 30 December 2026) decide this design:

| Route | Allowed? | Use |
|---|---|---|
| Run the **unmodified Claude Code** program; the user signs in through Anthropic's own screens | Yes | **Default** |
| The user's own **API key** from Claude Console or a supported cloud provider | Yes | Second option |
| Our own "Log in with Claude.ai" button | **No**, unless Anthropic approves it | Never build |
| Reading or storing the user's Claude.ai credentials | **No** | Never build |

Also required: do not remove any of Claude Code's sign-in methods, and do not use "Claude Code" or Anthropic branding in our product name. "Hemoglobin IDE" is fine on that point.

**First run:** Hemoglobin looks for Claude Code. If it is missing, it links to Anthropic's installer. If it is signed out, it opens Claude Code's own sign-in and waits. Hemoglobin stores nothing.

**Unsettled:** how much a subscription covers when another program drives Claude Code. Sources conflict and the rules have changed before. Check Anthropic's support pages before release, and tell users which account pays.

## Connecting

Claude Code runs as a child process that reads and writes JSON lines and stays open between messages.

**Verified** here with version 2.1.358 and a stand-in for the API, at no cost:

| Step | Result |
|---|---|
| Session ready | 0.12 s |
| Interrupt acknowledged | 7 ms |
| Turn ended | 11 ms, reported as an interrupted turn |
| New instruction sent to the same session | Accepted, with the earlier request and interruption still in its history |

Real answers add network and model time. The raw interrupt message is used by Anthropic's SDKs, but we did not find it documented for programs that drive the CLI directly. So the adapter checks the capabilities Claude Code announces at startup, pins a tested version range, and falls back to ending and resuming the session.

**Adapter:** begin with `claude-agents-sdk-blood`, an unofficial MIT port that targets Blood 0.0.26. It covers interrupt, permission questions, tools that run inside our own process, and session resume. Its automatic tests run on Linux, with macOS on request, and **not on Windows**. Read it fully, then pin or adapt it.

```blood
// Sketch, not compiled
service Agent {
    fn start(spec: SessionSpec) -> SessionId fails { AgentError }
    fn send(id: SessionId, message: UserInput) fails { AgentError }
    fn interrupt(id: SessionId) fails { AgentError }
    fn next(id: SessionId) -> AgentEvent fails { AgentError }
    fn close(id: SessionId) fails { AgentError }
}
```

Everything else in Hemoglobin uses this interface. A later direct-API version would implement the same five operations.

## Two kinds of session

| | Conversation | Worker |
|---|---|---|
| Purpose | Talk, plan, direct, reshape the workspace | Carry out one task |
| Tools | Workspace, tasks, knowledge, reading, looking at previews | Files, builds, tests, engines, dependencies |
| Changes source? | No | Yes, within its task |
| Length of turns | Short by rule | As long as needed |
| Count | One per project | One in the MVP, more later |

## Tools Claude receives

Tools run inside Core and travel over the same pipe, so no local server or port is needed.

| Group | Tools |
|---|---|
| Workspace | `workspace_get`, `workspace_apply`, `workspace_undo`, `layout_save`, `layout_load`, `layout_list` |
| Panels | `panel_make`, `panel_read`, `look` (a picture of the window or one panel) |
| Tasks | `task_list`, `task_create`, `task_update`, `task_pause`, `task_resume`, `task_cancel` |
| Running software | `run_build`, `run_tests`, `run_start`, `run_stop`, `logs_read` |
| Preview and engines | `preview_look` (image), `engine_describe`, `engine_get`, `engine_set`, `engine_step`, `engine_observe` |
| Knowledge | `knowledge_search`, `knowledge_read`, `knowledge_record` |
| Recovery | `checkpoint_create`, `checkpoint_diff`, `checkpoint_restore` |
| Asking the user | `ask_user`, `request_approval` |

File editing, search and commands use Claude Code's own tools, filtered by our [policy](11-security-and-permissions.md). Avoid blanket pre-approval: a tool allowed in advance skips the permission question.

**Built so far:** the workspace, panel and task functions for the conversation; `product_show`, `product_tune`, `product_try` and `product_export`; `knowledge_save`, `knowledge_find` and `knowledge_remove`; `ask_file`, which opens a file picker for the user; `library_find`, `library_use` and `library_keep` for [libraries in Blood](15-blood-libraries.md#hemoglobin-builds-them-itself); and `task_report` for the worker. Builds and tests run as ordinary commands of the worker, and checkpoints are made by Core itself, so neither needs a function.

Keep the list small. Engines do not add tools of their own; Claude discovers their objects with `engine_describe`.

## What Claude knows

At session start Core supplies a short brief: what Hemoglobin is, the project's goals and preferences, current tasks, the workspace, connected engines, and which knowledge records to read for more. During work, Core adds only relevant events, such as "the user paused terrain".

Update by adding to the conversation, not rewriting it. Current Claude models require history to stay unchanged, and it keeps prompt caching effective.

## What the user can send

| Input | MVP | Handling |
|---|---|---|
| Text, screenshots, sketches, images | Yes | Images attach directly to the message |
| Documents, source and project files | Yes | Stored in the project and read by Claude |
| Handling the result: click, grab, push, play | Yes | Sent as the engine path, such as `game/wheels/rear_left`, with what was done and what happened |
| Voice | Later | Local speech to text, then a normal message |
| Audio and video files | Later | Transcript and selected frames |

Every item is saved as project context, with its source, so it survives the conversation.

**Built:** files and pictures pasted into the message box or chosen when Claude asks. They wait above the box and go with the next message; "Remove" takes them back. Pictures are attached to the message, other files are read by Claude from `.hemoglobin/local/given/`, which stays out of git. Dropping files on the window is not possible yet, because Blood's window library doesn't report it.

## Skills

Claude may suggest a skill. Installing one shows its source, files, and any scripts, and needs approval. Skills are pinned to a version and listed in `project.json`.

## Cost control

Using as few tokens as possible is a permanent rule of the owner, for building Hemoglobin and for how it runs. The conversation session stays small, knowledge is looked up instead of preloaded, unchanged context is cached, checks run without Claude where possible, and a second session runs only when there is work for it.

- Each task has a budget. Claude Code offers a maximum spend per session.
- The interface shows spending per task and per day, labelled an **estimate**, because Claude Code's own figure is a client-side estimate. For subscription sign-in, show usage and not a bill.
- For API-key use, Opus 5.6 lists at $4 per million input tokens and $20 per million output, and needs 30-day data retention. Check current prices at release.
- Work pauses at the budget and asks. It does not silently switch to a cheaper model.
