# 09. Persistent project knowledge

Conversations end. The project's understanding must not. Knowledge therefore lives **in the project**, in files a person can read, not inside a chat history.

## Three layers

| Layer | Holds | Form | Shared through git? |
|---|---|---|---|
| **Records** | What is true and decided | Markdown files | Yes |
| **Events** | What happened, exactly | Local database | No, may contain private details |
| **Index** | Fast search | Database, rebuilt at any time | No |

If they disagree, records beat the index. Events show how a record came to be.

## What is built

One short Markdown file per record in `.hemoglobin/knowledge/`, meant to be shared with the project. Each says what kind it is and whether the user said it or Claude concluded it. New conversations and tasks start with this background, shortened if it is long, and both sessions can look up the rest with `knowledge_find`. The conversation can save, replace and remove records.

Not built: the folders per kind, links between records, statuses, the separate index, and review of old records. The rest of this page is the design.

## Records

```text
.hemoglobin/knowledge/
├── brief.md            Purpose, audience, what "good" means
├── preferences.md      Taste and working style
├── principles.md       Design rules to hold
├── decisions/          One file per decision
├── features/           Planned and finished features
├── defects/            Problems, causes, fixes
└── references/         Images, sketches, documents, with notes
```

```markdown
---
id: decision-0007
status: accepted            # proposed | accepted | replaced
date: 2027-01-04
source: user                # user | claude | observed
events: [4102, 4180]
affects: [vehicle, suspension]
---
# Soft suspension with strong damping

The car should float over bumps, not bounce.
Spring 18 kN/m, damping ratio 0.9. Rejected stiffer springs: "feels like a toy".
```

`source` matters most. **What the user said is never mixed up with what Claude concluded.** Claude's conclusions about taste stay `proposed` until the user confirms them.

## How knowledge gets in

| Moment | Action |
|---|---|
| User states a goal, preference or decision | Recorded at once, with the exact words |
| Claude makes a significant technical choice | Recorded as a decision with reasons |
| A defect is fixed | Cause, fix and the test that proves it |
| A task ends or pauses | Handoff note |
| Image, sketch or file arrives | Stored with what the user said about it |

A quiet notice shows each save, with undo. Records stay short. A new decision *replaces* an old one and links to it, so the history survives.

Not recorded: credentials, unrelated private remarks, or guesses about the user.

## How Claude uses it

1. A new session gets the brief, preferences, principles, open tasks and a **list** of other records.
2. It searches and reads more only when needed.
3. Before contradicting an accepted decision, it must raise it with the user.

Start with full-text search, which Blood's database includes (**Documented**). Add meaning-based search only if real projects show that text search misses things.

## Conversations

Full transcripts stay local and searchable: "what did we say about the camera?" returns the actual words and date. Claude Code also keeps its own session files. Those help resume a session but are not our record, because their format is not ours.

## Keeping it healthy

- Core checks links and required fields automatically.
- Claude reviews records at milestones and proposes merging or retiring old ones. It does not silently delete.
- The user corrects records by saying so. The files stay readable, and if one is changed outside Hemoglobin it is noticed and re-indexed.
- Export is a folder copy. Nothing is locked in.
