# 11. Security and permissions

Claude will run code it just wrote, on the user's own computer. The aim is to make ordinary work smooth, harmful mistakes hard, and everything visible.

**Plain statement for the MVP: on Windows this is a set of guardrails, not a secure sandbox.** Code that Claude builds and runs has the user's rights. Hemoglobin must say so.

## Who might cause harm

| Source | Example | Main protection |
|---|---|---|
| Claude's mistake | Deletes the wrong folder | Checkpoints, limits to the project folder, approvals |
| Hidden instructions in files or web pages | "Send the keys to this address" | Content is treated as data; network and secret limits; approvals show the real action |
| A bad package, engine or skill | Runs on install | Pinning, review, approval, no secrets in its environment |
| Generated code | Uses all memory | Job limits, timeouts |
| Another person's shared project | Carries harmful tools or rules | New projects open as untrusted |

## Permission levels

Every action is checked by Core before it happens. Claude cannot grant itself permission.

| Action | Default |
|---|---|
| Read project files, search, look at previews | Allow |
| Change the workspace | Allow, undoable |
| Edit files in the project | Allow, checkpointed |
| Build, test and run the project | Allow, with limits |
| Run other commands | Ask, with "allow this kind in this project" |
| Add a dependency, engine or skill | Ask, showing source, version, license and access |
| Reach a new internet address | Ask, once per address |
| Read or write outside the project | Ask |
| Delete many files, rewrite git history | Ask, with a checkpoint first |
| Publish, deploy, send, buy, control real devices | **Always ask, each time** |
| Read stored credentials, change these rules | **Never** |

**Built:** the table for the worker's own tools, except that adding a dependency, reaching an address and deleting files are recognised as commands that are not ordinary Blood ones, so they are asked about as such. Commands that install, send or delete can't be allowed for good. A command with pipes, redirects or several parts is always asked about, because its first word doesn't say what will run. A program that a test starts is not looked into.

Later, the user can choose **Careful** (ask before edits), **Normal** (above), or **Flow** (fewer questions inside the project). No mode removes the last two rows.

An approval shows the exact command or change, why Claude wants it, what it affects, and whether it can be undone. It covers only that. It waits without blocking the conversation, and silence is never consent.

**Approvals must be drawn by the shell itself**, in a style that tools and previews cannot copy, so nothing Claude builds can imitate one.

## Isolation, in stages

| Stage | Protection | Status |
|---|---|---|
| MVP | Separate processes, Job Objects with memory and process limits, timeouts, cleaned environment, permission checks | Blood uses Job Objects to end children (**Documented**). We found no memory limit option in it, so we call the Windows functions for that from Blood. Untested |
| Next | Restricted Windows accounts and tokens, with firewall rules, for generated programs | OpenAI described this approach for its own Windows agent; needs administrator rights once |
| Option | Run workers in WSL2, where Claude Code's own command sandbox works | **Documented**. Awkward for Windows previews |
| High risk | Disposable virtual machine | Later |

Claude Code's command sandbox does not cover native Windows, and its docs say it is not a security boundary. Path checks on commands can also be tricked. Do not describe either as isolation.

## Credentials

- Claude sign-in belongs to Claude Code. Hemoglobin never reads it.
- API keys go to Windows Credential Manager, never into files, logs or project knowledge. Any program run by the same user can read that store, so it protects against leaks, not against malware.
- Child programs receive a short list of environment variables, not everything.
- Logs and event data are scanned for common secret patterns before saving. This reduces accidents and is not a guarantee.

## Undo and history

- Checkpoints as in [07](07-async-conversation-and-execution.md#checkpoints).
- History shows who did what: user, conversation, worker, tool or engine, with the command, result and files.
- The log is append-only for the application. It is not tamper-proof against someone with access to the computer.

## Resource and cost limits

Limits exist per task and overall: spend, time, processes, memory, disk and output size. Reaching one pauses the work and asks. Hitting a limit is never reported as success.

## Privacy

Prompts, relevant files and screenshots go to Anthropic when Claude works. First run says this. `project.json` can list paths Claude must not read, and Core applies that to its own tools. Programs Claude runs could still read them until the "Next" stage above. Hemoglobin itself sends no usage data by default.

## Blood-specific cautions

Blood's ownership checker has known gaps, and its cryptography and TLS are unaudited (**Documented**). So: let Claude Code make the connections to Anthropic, use the system `git` for downloads, keep risky file parsing out of Core, and do not claim memory safety as a security feature.
