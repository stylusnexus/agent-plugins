---
name: quick-recap
description: Close a finished piece of work with one short traffic-light line that tells the reader where things stand, and optionally add that habit to AGENTS.md or CLAUDE.md as a standing instruction. Use when the user says "add a status line", "end with a status line", "green yellow red status", "traffic light at the end", "tell me if you're done or blocked", "quick recap status line", or asks to make this a permanent rule.
---

# Quick recap

A finished response ends with a single line that says whether the job is
done, nearly done, or stuck. The reader should know the state without
scrolling back through the reply.

## The three markers

Start the line with exactly one of these, then a space and the statement:

| Marker | Meaning | The line must say |
| --- | --- | --- |
| 🟢 | The request is fully complete. | The concrete outcome. |
| 🟡 | Complete, with one non-routine follow-up left. | That follow-up. |
| 🔴 | Work cannot continue without the user. | What the user must supply. |

- Routine next steps such as commit, push, or open a pull request do not
  make a reply 🟡. They stay 🟢.
- 🔴 is only for blockers the agent cannot clear itself. If a command, a
  file read, or a quick check would unblock it, do that instead.

## Rules for the line

- Keep it under 100 characters.
- Make it the very last line. No sign-off, summary, divider, offer, or
  trailing filler after it.
- Name something real. "Done" or "All good" says nothing and fails.
- Emit it only when a piece of work was finished. Skip it on turns that
  only ask or answer a clarifying question.

Examples:

- `🟢 Login timeout raised to 30s; auth tests pass`
- `🟡 Migration written; needs a run against staging data`
- `🔴 Need the production API key to test the webhook`

## Making it a standing instruction

When the user wants the habit to persist:

1. Pick the target: the project `AGENTS.md` or `CLAUDE.md`, or the
   user-level equivalent. If the user declines, stop.
2. Read the file and look for an existing status-line block. If one is
   there, leave it and do not add a second copy.
3. Add a short block that restates the markers and the rules above.
4. Write only as the host's approval and permission rules allow. If
   approval is needed, get it first. Never bypass or auto-approve.

## Checking a response

- Pass: the last line starts with exactly one of 🟢, 🟡, or 🔴, is
  under 100 characters, and nothing follows it.
- Fail: the line is missing, is not last, has content after it, uses
  vague wording, or uses 🔴 for something the agent could have done.
