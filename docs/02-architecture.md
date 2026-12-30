# 02. System architecture

The rule behind the design: **nothing slow or risky runs in the same process as the interface.**

```mermaid
flowchart TB
  U((User)) <--> SH
  subgraph App["Hemoglobin (Blood)"]
    SH["Shell<br/>draws the workspace, takes input"]
    CO["Core<br/>event log, tasks, workspace, permissions, knowledge"]
  end
  SH <-->|JSON messages over pipes| CO
  CO <-->|stream-json| CS["Conversation session<br/>(Claude Code)"]
  CO <-->|stream-json| WS["Worker sessions<br/>(Claude Code)"]
  CO <-->|engine protocol| PV["Preview / engine processes"]
  CO --> BT["Builds, tests, commands"]
  CO --> ST[("Project folder:<br/>source, git, knowledge")]
  CO --> DB[("Local database:<br/>events, index")]
```

## The processes

| Process | Job | If it crashes |
|---|---|---|
| **Core** | Owns all state. Starts and stops everything else. Decides permissions | Reopens from the event log. Work in progress is marked interrupted |
| **Shell** | Draws the workspace document. Holds no unique data | Core restarts it with the same layout. Claude keeps working |
| **Conversation session** | Always free to talk. Turns requests into tasks and layout changes | Core resumes it, or starts a new one with project knowledge |
| **Worker session** | Does one task: edits, builds, tests | Task is marked failed. Files return to a checkpoint if the user wants |
| **Preview / engine** | Runs the user's software | Panel shows the crash and its log. Nothing else is affected |

**Core is the parent of every other process.** On Windows, Blood places child processes in Job Objects that end with their parent (**Documented**), so closing Hemoglobin should leave nothing running. Core and Shell talk over ordinary pipes, so no network port is opened.

Splitting Core from Shell costs some complexity. It is worth it because Blood's Windows UI is the least proven part, and because it lets Hemoglobin update its own interface while Claude works.

## One source of truth: the event log

Everything that happens is appended to one ordered log: messages, task changes, tool calls, file changes, builds, approvals, layout changes, spending.

- **The screen** is a view of the log.
- **Both Claude sessions** learn what the other did from the log.
- **History, undo and recovery** come from the log.
- **Status cannot be invented**, because a task changes state only when a matching event exists.

```json
{"seq": 4182, "at": "2027-01-04T18:22:07Z", "actor": "worker:t-31", "task": "t-31",
 "type": "check.finished", "data": {"command": "blood test", "exit": 0, "passed": 14, "failed": 0}}
```

Large outputs are saved as files and referenced from the event.

## Core's internal services

| Service | Responsibility |
|---|---|
| `events` | Append, subscribe, replay |
| `tasks` | Queue, priority, state, checkpoints, budgets |
| `agents` | Start, feed, interrupt and resume Claude sessions |
| `workspace` | Validate and apply layout operations, undo, saved layouts |
| `policy` | Allow, ask or refuse every action |
| `runs` | Builds, tests and commands, with limits |
| `engines` | Start engines, route the protocol |
| `knowledge` | Project records and search |
| `vcs` | Checkpoints and restore through git |

Each is a Blood service supplied as a layer, which is how Blood swaps real implementations for test ones (**Documented**). Clock, Claude, git and the filesystem can all be faked in tests.

## Walkthrough: the suspension example

> "Stop working on the terrain. The vehicle suspension is not behaving the way I envisioned. Open a visualization showing the forces acting on each wheel and focus on correcting that."

1. Shell shows the message at once. Core logs it and sends it to the conversation session, which is free because it does no long work itself.
2. That session calls `task_pause(terrain)`. Core interrupts the worker, saves a checkpoint and marks terrain **paused**, not done.
3. It calls `workspace_apply` to open a `vectors` panel bound to `engine:game/wheels/*/forces`.
4. It calls `task_create("Correct suspension", priority: now)`. A worker starts with the user's exact words, the terrain checkpoint and the engine's object list.
5. The worker reads live wheel forces, changes spring values in the running game, watches the result, then writes the good values into source and runs tests.
6. The conversation session reports what changed. Terrain stays paused, one click or sentence from resuming.
