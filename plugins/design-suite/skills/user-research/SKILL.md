---
name: user-research
description: "Use when the user asks to plan user research (an interview guide, a usability test or a survey), or to synthesize research results, transcripts, session notes, survey responses or support feedback into themes with evidence."
---

# User research

Plan studies that can change a decision, and report only what the material shows. An AI walkthrough or persona is not user research.

## When to use

- Writing an interview guide, usability test plan or survey.
- Turning supplied notes, transcripts, responses or feedback into themes.

Not for: expert review of an interface with no participants (use `ui-ux` or `accessibility-review`), tree tests and card sorts for navigation (use `information-architecture`), or measuring where bot conversations fail (use `conversation-design`).

## Plan

1. State the decision the research informs, the questions to answer, and what result would change the plan. Mark unknowns MISSING INFORMATION.
2. Check what existing evidence already answers.
3. Pick the method: interviews for why and how people do things now; usability test for whether they can complete a task; survey for how often something is true in a defined group. Say what it cannot show.
4. Define who to include and exclude, how many sessions are planned and why, and how they could be found. A planned number is a recommendation, not a count of participants.
5. Draft the instrument:
   - **Interview guide:** consent script, warm-up, open questions about recent real events, neutral probes, close. No leading, hypothetical "would you use" or double questions.
   - **Usability test:** realistic scenarios that do not name the button, success criteria per task, what to observe, think-aloud instruction, debrief.
   - **Survey:** one idea per question, balanced scales, "not applicable" options, the fewest questions that answer the research questions.
6. State consent, recording, data storage and deletion, and incentives. Flag sensitive topics or minors for the owner.

## Synthesize

1. List the sources received, with their type and count as supplied. Say what is missing or unreadable.
2. Extract observations one at a time, each with a source reference (file, participant code, line or response ID). Replace names with codes.
3. Group observations into themes. Keep contradicting evidence with the theme it contradicts.
4. Per theme: statement, evidence, how many of the supplied sources support it, confidence with reason, and what it does not establish.
5. Separate what people did, what they said, and your interpretation. Rank by effect on the task and on the decision, not by how often it was mentioned alone.
6. Recommend next steps and the questions still open.

## Output format

- **Plan:** decision, questions, method and limits, participants, instrument, consent and data handling, analysis approach.
- **Synthesis:** sources, themes table (theme, evidence, support, confidence), contradictions, implications, open questions.

## Boundaries

- Never invent quotes, participants, counts, percentages or findings. Quote only verbatim from supplied material; anything else is labelled a paraphrase. Where a requested fact is absent, write "Not found".
- Do not contact, invite, recruit or message participants, and do not publish or send a survey, without the user's explicit yes. Drafting an invitation is not sending it.
- Do not put participant personal data into outside services or committed files.
- Small samples do not give population rates; say so.
