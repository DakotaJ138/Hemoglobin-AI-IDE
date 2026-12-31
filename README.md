# Hemoglobin-AI-IDE

An AI-first development environment, written mainly in [Blood](https://github.com/anomalyco/blood). Claude operates it. The human directs it. Conversation is the main interface, and the workspace changes shape on request.

The design is in `docs/`, the code in `apps/` and `modules/`.

## The short version

**It is feasible, and the hardest idea is the one that tested best.** A workspace described as data was rearranged in a running Blood window in about 0.2 ms, keeping its state. A Claude answer was interrupted and redirected in milliseconds. Both were then repeated on Windows and passed.

**The main risk was Windows, and the first tests there are good.** A real Blood window opened, accepted simulated typing, resized and switched layouts in about 0.5 ms. A 25-minute run showed no leak. A second monitor, sleep and wake, and real keyboard use are left for real use. Blood itself is early pre-alpha and changes quickly, so that risk remains. ([Results](docs/evidence.md#windows-results))

**The design in five decisions:**

1. **The workspace is a document, not code.** Claude edits it through a small set of checked operations. Every change can be undone. ([06](docs/06-dynamic-interface.md))
2. **Talking and working are separate Claude sessions.** One session always answers. Others do the work and can be stopped without silencing the first. ([07](docs/07-async-conversation-and-execution.md))
3. **Claude Code is the engine, unmodified.** The user signs in through Anthropic's own flow and Hemoglobin never holds the credential. ([05](docs/05-claude-integration.md))
4. **Previews and engines run in their own processes** and speak one protocol, so Claude can read and change live objects, not only source code. ([08](docs/08-live-preview.md), [10](docs/10-engine-framework.md))
5. **Status comes from evidence.** A task is "completed" only when a recorded check passed. ([07](docs/07-async-conversation-and-execution.md#task-states))

## Try it

Three parts work: a window where you talk to Claude and reshape the workspace by asking, work on your project that you can stop, change and continue at any moment, and the product itself, running in the window where you can handle it. You need [Blood](https://github.com/anomalyco/blood) 0.0.26, git, and Claude Code, signed in once with the `claude` command. In this folder, on Windows:

```
blood build core.main -o target/app/hemoglobin.exe
blood build shell.main -o target/app/hemoglobin-shell.exe
target\app\hemoglobin.exe C:\path\to\your\project
```

On Linux, leave out `.exe`. Escape stops everything, Ctrl+Shift+Z undoes the last layout change. Things to say:

- "Give me a whiteboard" or "I want a place to type notes": Claude writes the panel, and it appears a few seconds later.
- "Build me a program that ...": a worker starts on it while you go on talking. "Wait", "do it differently" and "carry on" work at any time.
- "Make me a little game where a car drives over hills": it runs in the window and is updated as Claude works. Play it, grab things, then say how it feels: "too bouncy". Claude knows what you did.
- "Show me the force on the wheels while I play": a live graph beside it.
- "Remember that I like soft suspension": it is written down in the project and known in every later conversation.
- Paste a screenshot or a file into the message box with Ctrl+V: it goes with your next message.
- "Build a library that does what Clipper does": Claude writes it in Blood, tests it, and every later project can use it.
- "Give me the program": the product becomes a file in `build/` that runs without Hemoglobin. It still needs whatever Blood's window library needs on that computer.
- "Show me what it is changing", "show me the log".

Claude asks in a yellow bar before it does anything risky. What comes next is in the [roadmap](docs/13-roadmap.md).

Checks: `blood test`, then build `crash.main`, and `journey.main` as `hemoglobin-shell` beside `hemoglobin` and `standin` (from `standin.main`), and run them; `hemoglobin-shell interrupt` interrupts tasks 20 times. No account is used.

## AI-first, not human-first

**Claude does the work. The human asks, looks, and gives feedback.** Hemoglobin is an IDE, not an engine or a set of manual tools. This is the owner's rule and it shapes every part:

- **Tools are functions for Claude**, not buttons for people. A person never has to measure, draw, drag or tune to get a result.
- **The result should feel real.** The person can pick up, turn, push and try what is being made, as close as possible to holding the finished thing.
- **The screen is for conversation, seeing results and giving feedback.** It has no toolbars, property editors or drawing tools.
- **We build only what replaces the manual labor.** When rewriting a library, everything that existed to serve a human operator is left out.
- **Authority stays human.** Stop, undo, approvals and pointing at something to discuss it are ways to direct, not labor.

Example: for a bracket, an engineer would measure and draw contours. Here the person says what it must hold and where it mounts. Claude computes the shape, checks strength and clearances by calling functions, and shows the result. The person says "thinner, and round the corners", and Claude updates it.

## The language rule

**Hemoglobin is written in Blood.** This is fixed by the project owner. It covers the application, engines, tools, tests and build scripts. Libraries that exist only in other languages are [rewritten in Blood](docs/15-blood-libraries.md). Blood is also the default language for what Claude builds with it, so the environment and its products share one language, one skill set and one body of knowledge. The [stack document](docs/03-technology-stack.md#the-blood-rule) says how this is enforced and lists every outside program we still rely on.

## Documents

| # | Document | Answers |
|---|---|---|
| 01 | [Feasibility](docs/01-feasibility.md) | Can this be built, and what could stop it? |
| 02 | [System architecture](docs/02-architecture.md) | What are the parts and how do they talk? |
| 03 | [Technology stack](docs/03-technology-stack.md) | What do we use, reuse and avoid? |
| 04 | [Project structure](docs/04-project-structure.md) | Where does everything live, and how is Blood kept up to date? |
| 05 | [Claude integration](docs/05-claude-integration.md) | How does Claude connect, sign in and act? |
| 06 | [Dynamic interface](docs/06-dynamic-interface.md) | How does the workspace reshape itself? |
| 07 | [Conversation and execution](docs/07-async-conversation-and-execution.md) | How can you talk, interrupt and redirect at any time? |
| 08 | [Live preview](docs/08-live-preview.md) | How do changes appear without restarting? |
| 09 | [Project knowledge](docs/09-project-knowledge.md) | How does the project remember? |
| 10 | [Engine framework](docs/10-engine-framework.md) | How do games, physics, CAD and others plug in? |
| 11 | [Security and permissions](docs/11-security-and-permissions.md) | What may Claude do, and what protects the user? |
| 12 | [MVP](docs/12-mvp.md) | What is the first version, and how do we know it works? |
| 13 | [Roadmap](docs/13-roadmap.md) | In what order, and what must be true to move on? |
| 14 | [Limits and open decisions](docs/14-limitations-and-open-decisions.md) | What is unsolved or needs a choice? |
| 15 | [Blood libraries](docs/15-blood-libraries.md) | Which libraries exist in Blood, which do we rewrite, and in what order? |
| A | [Evidence](docs/evidence.md) | What was tested, read or assumed? |
| B | [Blood ecosystem survey](docs/blood-ecosystem.md) | Which existing Blood projects can we reuse? |

## How sure is each claim?

| Label | Meaning |
|---|---|
| **Verified** | Run during this study, on the platform named beside it. The result is in [Evidence](docs/evidence.md). |
| **Documented** | The project's own docs or source say so. Not run here. |
| **Assumption** | Our judgment or an estimate. Needs proof before we depend on it. |

Statements about how Hemoglobin *will* behave are design, not fact.
