# 07. Conversation and execution

**The user can always speak and is always heard.** Work never holds the conversation, because they are separate Claude sessions coordinated by Core.

## Why two sessions

Claude Code accepts messages while it works, but passes them on only after the current tool call finishes (**Documented**). If that call is a long build, one session cannot answer. A second session, kept free of long work, can.

The cost is extra tokens and the risk that the two disagree. Core reduces both by keeping the conversation session's context short and making the event log the shared truth.

## Three speeds of response

| Speed | What | Needs Claude? |
|---|---|---|
| Immediate | Message shown, Stop, pause, undo, layout undo, opening saved layouts | No |
| One short reply | Understanding a request, creating or redirecting tasks, reshaping the workspace | Yes, conversation session |
| Ongoing | Building, testing, simulating | Yes, worker |

**Stop never depends on a model.** It interrupts Claude, ends child processes, saves a checkpoint and logs it. If Claude does not stop within two seconds, Core ends its process and resumes the session later.

On typed messages, Core does not guess intent from keywords. "Stop working on the terrain" goes to the conversation session, which pauses that task alone. Meanwhile the interface shows the message as received, and Stop is one click away.

## Task states

```mermaid
stateDiagram-v2
  [*] --> planned
  planned --> active: started
  active --> checking: worker says it is ready
  checking --> completed: required checks passed
  checking --> active: checks failed, continuing
  checking --> failed: cannot continue
  active --> waiting: needs an answer or approval
  waiting --> active
  active --> paused: user or priority change
  paused --> active: resumed
  active --> failed
  planned --> cancelled
  active --> cancelled
  paused --> cancelled
```

- **Claude cannot set `completed`.** It can only ask for checking. Core completes a task when its recorded evidence passes.
- **Evidence** is chosen when the task is created: a test, a successful build and run, an engine measurement, or the user's own approval for matters of taste.
- If nothing can be checked, the task ends as **completed, unverified**, and looks different.
- Progress shows real events ("running tests, 9 of 14 done"). There is no invented percentage.
- After a crash, active tasks reopen as **interrupted**, not active.

## Interrupting, redirecting, resuming

Each task keeps its objective in the user's words, its evidence, priority, session, checkpoint, budget, and a **handoff note**: what is done, what is half done, what was planned.

| Request | What Core does |
|---|---|
| Pause | Interrupt, checkpoint, mark paused. The session itself remembers what was planned, so no note has to be written and paid for |
| Hard stop | Interrupt, end processes, checkpoint. The note is built from events alone |
| Redirect | Interrupt, add the new objective to the same session, continue |
| Reprioritize | Pause the current task and resume the other. Reordering the queue is not built |
| Resume | Restore context. If files changed since, tell the worker what changed first |
| Cancel | Stop, then offer to keep or undo its changes |

**Built and tested**, except reordering ([results](evidence.md#phase-2-results)). A task also pauses by itself after 400,000 tokens, and says so.

## Files under several tasks

- **MVP:** one worker may change files at a time. Builds, previews and conversation continue beside it.
- **Later:** each writing task gets its own git worktree. Core merges finished work, runs checks on the result, and asks about conflicts. The preview shows which version it runs.

## Checkpoints

Core takes one before each task, before risky steps, on pause, and when checks pass. They are git commits in a repository of Hemoglobin's own, `.hemoglobin/local/checkpoints`, so the user's repository, branch and staged files are never touched, and a project without git works too.

Limits to be honest about: checkpoints cover project files not ignored by git. They do not undo emails, deployments, database changes or installs outside the project. Those need approval beforehand. Large ignored assets need their own policy.

## Work that is allowed to run at once

Blood's structured concurrency ties each running piece to an owner, so ending the owner ends the piece. Core applies limits to Claude sessions, builds, engines and memory. Default priority: user input, then stopping things, conversation, previews, builds, background work.

## Failure handling

| Failure | Response |
|---|---|
| Network loss or usage limit | Pause with the reason; retry with increasing delays; keep local tools working |
| Claude session crash | Resume it, or start fresh from the handoff note and knowledge |
| Repeated failed attempts | After three similar failures, stop and explain, instead of spending more |
| Core crash | Rebuild from the log; end leftover processes; offer the last checkpoint |
| The two sessions disagree | The event log wins; the user's latest words outrank both |
