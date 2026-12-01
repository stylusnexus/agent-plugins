---
name: writing-clearly-and-concisely
description: Applies the usage and composition rules from William Strunk Jr.'s 1918 The Elements of Style to make any prose a person will read clearer and shorter. Use for documentation, commit and PR text, interface strings, errors, code comments, reports, explanations, and any other human-facing text you draft or edit.
---

# Writing clearly and concisely

This is a clarity and concision pass: what to cut, what order things go
in, and how sentences are built. It does not set tone. A casual or
personal voice is the job of the sibling skill `human-writing`. When a
piece needs both, run this skill first and `human-writing` second.

## Source

The rules come from William Strunk Jr., *The Elements of Style* (1918),
which is in the public domain. The bundled file
[elements-of-style.md](elements-of-style.md) is that text adapted to
Markdown. The rule summaries below are paraphrases of it, not quotations.

## The reference file

The file is large: about 71 KB, roughly 12,000 tokens. Load it only when
you are actually drafting or editing prose, not every time this skill is
mentioned. It has three parts:

- Section II, elementary rules of usage (rules 1 to 7).
- Section III, elementary principles of composition (rules 8 to 18),
  including [rule 13](elements-of-style.md#rule-13-omit-needless-words).
- Section V, an alphabetical glossary of commonly misused words and
  expressions. Use it to settle a specific word-choice question, such as
  whether a word fits a given sense.

There is no Section IV in the file.

## Rule digest

Enough to work from without loading the file. Rules marked ★ do the most
good in technical writing.

### Usage

1. Form the possessive of a singular noun with 's, even when the noun
   ends in s: the bus's route, Charles's laptop.
2. In a list of three or more, put a comma before the final "and" or
   "or".
3. Set off a parenthetic phrase with a comma on both sides, or with none.
4. Put a comma before the conjunction that joins two independent clauses.
5. Do not join two independent clauses with only a comma. Use a
   semicolon, a conjunction, or two sentences.
6. Do not chop one sentence into two with a full stop, leaving a
   fragment that cannot stand alone.
7. An opening participial phrase must describe the grammatical subject
   that follows it. "Having timed out, the client retried the request",
   not "Having timed out, the request was retried".

### Composition

8. Give each paragraph one topic.
9. Open a paragraph with a sentence that tells the reader its topic.
10. ★ Prefer the active voice. "The parser rejects the file", not
    "The file is rejected by the parser".
11. ★ Say what is, not what isn't. "Forgot" beats "did not
    remember"; "fails" beats "does not succeed".
12. ★ Choose definite, specific, concrete words over vague, general,
    abstract ones. "Returns 404" beats "produces an error condition".
13. ★ Cut needless words. Every word should do work; "the fact that"
    and "in order to" rarely do.
14. Break up runs of loose sentences strung together with "and",
    "but", and "which".
15. Put parallel ideas in parallel grammatical form.
16. ★ Keep related words together, and place a modifier next to the
    word it modifies.
17. In a summary, stay in one tense.
18. ★ Put the word or idea you want to stress at the end of the
    sentence.

## How to apply it

- Use judgment. Some 1918 conventions, including several glossary
  verdicts such as the old "should" versus "would" distinction, clash
  with modern technical style. Treat them as advice, not law.
- Keep every fact and the meaning intact while cutting. If a shorter
  version drops a condition, a number, or a caveat, it is wrong.
- Never apply this pass to wording a person wrote themselves in a redline
  or markup session. Their words are final.

## When context is tight

Draft with your own judgment and the digest above. If subagents are
available, hand the draft and `elements-of-style.md` to one for a
copyedit, and take back its revision. If they are not (for example in a
chat app), the digest alone is enough. Nothing in this skill requires
subagents, scripts, or network access.

## Example

Request: "Tighten this error message using the clear writing rules."

Before:

> An error has occurred due to the fact that the configuration file that
> was specified could not be located by the system. Please make sure
> that the file exists and try again.

After:

> Config file not found: ./app.toml. Check the path and try again.

Applied: rule 13 (cut "due to the fact that", "by the system"), rule 10
(the passive "could not be located" became a direct statement), rule 12
(named the actual file instead of "the configuration file that was
specified"), rule 18 (the action the user takes comes last). The path in
the example is illustrative; use whatever path the program actually has.
