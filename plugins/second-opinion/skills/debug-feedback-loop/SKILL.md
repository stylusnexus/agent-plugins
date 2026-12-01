---
name: debug-feedback-loop
description: >
  Build a fast, repeatable pass/fail check for a bug before guessing at
  causes. Fits bugs that are hard to reproduce, flaky or nondeterministic,
  lack a clear repro, or where getting any signal at all is the bottleneck.
  A companion to the systematic-debugging skill, which owns root-cause
  discipline; this does not replace it. Run only when the user explicitly
  asks, for example with /debug-feedback-loop or by asking for a feedback
  loop for a bug. Never start this skill on your own.
---

# Debug Feedback Loop

Most debugging time is lost guessing without a way to tell whether a guess
was right. Fix that first. Build a check that you can run yourself, that is
fast and deterministic, and that says plainly whether the bug is present.
Every later step, from hypotheses to probes to the fix, depends on it, so
spend real effort here and do not give up early.

This skill supplies the reproduce step of `systematic-debugging`. Pair it
with `verification-before-completion` before claiming a fix and
`test-driven-development` for the regression test. Those skills come from
the superpowers plugin; if they are not installed, the steps below still
stand on their own.

The ideas here, including the ordered list of loop techniques, draw on the MIT-licensed `diagnose` skill in
[mattpocock/skills](https://github.com/mattpocock/skills).

## 1. Build the loop

Work down this list until one technique produces a signal you can trust:

1. **Failing test** at whatever level reaches the bug: unit, integration or
   end to end.
2. **HTTP script**, for example `curl`, against a running dev server.
3. **CLI run on a fixture**, diffing the output against a known-good
   snapshot.
4. **Headless browser** (Playwright) asserting on the DOM, console or
   network.
5. **Replay a captured artifact**, such as a request, payload, event log,
   HAR file or webhook body, through the code path in isolation.
6. **Throwaway harness**: one service, dependencies mocked, a single call
   into the failing path.
7. **Property or fuzz loop**: around 1,000 random inputs, watching for wrong
   output.
8. **Bisection harness** between two known states (commits, datasets,
   versions), scripted so `git bisect run` can drive it.
9. **Differential run**: the same input through two versions or configs,
   with the results diffed.
10. **Human in the loop**, as a last resort: a script that tells the person
    exactly what to do and captures what they see.

### Sharpen it

Once a loop exists, improve it:

- **Faster**: cache setup, trim start-up, narrow the scope.
- **Sharper**: assert the specific symptom, not just "it didn't crash".
- **More deterministic**: freeze the clock, seed random numbers, isolate the
  filesystem, cut live network calls.

### Flaky bugs

You do not need a perfect repro; you need a high enough hit rate to learn
from. Run the trigger many times, run copies in parallel, add load, narrow
timing windows, or inject delays. Keep going until the bug shows up often
enough to debug.

### When no loop is possible

State that no loop exists yet and what you attempted. Then request any one of these:

- access to an environment where the bug reproduces;
- a captured artifact: HAR file, logs, core dump, or a screen recording with
  timestamps;
- permission to add temporary instrumentation in production.

Do not move on to hypotheses without a loop.

## 2. Form hypotheses

Only once the loop reproduces the bug:

- Write 3 to 5 hypotheses and rank them before testing any.
- Each must be falsifiable, with a stated prediction: "if X is the cause,
  changing X makes the bug disappear" or "changing Y makes it worse". A
  hypothesis with no prediction gets sharpened or dropped.
- Let the user see your ranking before you test it. If nobody replies,
  carry on with your own ranking rather than waiting.

## 3. Probe

- Tie each probe to one hypothesis's prediction, and change one variable at
  a time.
- Prefer a debugger or REPL to log lines.
- Tag every temporary log line with a unique marker such as `[DBG-a4f2]`, so
  a single search for `[DBG-` finds and removes them all.
- For performance bugs, measure a baseline first (timer, profiler, query
  plan), then bisect. Measure before you fix.

## 4. Regression test, then fix

Add a failing regression test ahead of the fix, provided the test can exercise
the same call pattern that triggers the bug. If the bug needs several callers,
a test of just one can pass while the bug remains.

If no correct seam exists, report that as a finding, fix at the best seam
available, and recommend an architecture review once the fix lands.

## 5. Before calling it fixed

- Rerun the loop against the original, full scenario.
- Search for `[DBG-` and remove every probe.

## Example

A report says some invoice PDFs come out blank, maybe one in twenty, and no
one can make it happen on demand.

- **Loop**: a test that renders the PDF fails only sometimes, so step 1 is
  not reliable. Step 7 works: a script renders 1,000 invoices with random
  line items and counts blank pages. It reports 43 failures in 1,000, in
  under a minute.
- **Sharpen**: seed the generator and log the seed of each failure. Seed
  `81920` now fails every time.
- **Hypotheses**, ranked:
  1. Line items with an empty description break the layout. Prediction:
     filling the description fixes seed `81920`.
  2. A font fails to load under concurrency. Prediction: rendering
     serially removes all failures.
  3. Page height overflows with more than 40 items. Prediction: capping at
     40 removes the failures.
- **Probe**: add `[DBG-a4f2]` logs around the layout call. Hypothesis 1
  holds: filling the description fixes the seed, and every failing seed has
  an empty description.
- **Regression test**: render an invoice with an empty description through
  the same public render function the app uses; it fails. Fix the layout,
  watch it pass, rerun the 1,000-invoice loop (0 failures), remove the
  `[DBG-a4f2]` lines.
