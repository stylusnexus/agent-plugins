---
name: human-writing
description: "Drafts prose that reads as written by a particular knowledgeable person with a point of view, not a generic model or corporate voice. Also runs a meaning-preserving rewrite that strips machine-writing residue from supplied text when the user says 'humanize this' or 'humanise this'."
---

# Human writing

This skill handles register and voice. It has two modes:

- Compose mode, for writing new prose that sounds like a specific,
  informed person wrote it.
- Rewrite mode, for taking text someone hands you and removing the residue
  of machine writing without changing what the text says.

Cutting for length and fixing structure belong to the sibling skill
`writing-clearly-and-concisely`. When a piece needs both, run the clarity
pass first and this voice pass second. Voice work on a bloated draft gets
thrown away when the draft is cut.

## Picking the mode

Use rewrite mode when the request contains `humanize this` or
`humanise this` in any letter case, usually followed by a colon and
pasted text. Use compose mode for every other drafting request.

If the trigger arrives with no text, ask for the text and do nothing else.
Do not guess at a draft, and do not explain the method first.

## Rewrite mode

### What must survive

- The meaning, and the order in which claims appear.
- Every fact, number, proper noun, date, direct quote, citation, and link.
- Hedges that record real uncertainty. Deleting "probably" from a claim
  the author was unsure of changes the content, not the style.
- The author's personality. The job is to subtract residue, not to sand
  the text down to a neutral house voice.

### What you must not add

- New claims, examples, figures, or sources.
- Bridging sentences that carry information the original did not.
- Extra confidence. If the source says "may reduce", the rewrite does not
  say "reduces".

If fixing a passage would need a fact the text does not contain (a vague
"significant gains" with no number anywhere), leave the passage as it is
and flag it in the change log. Do not invent the number.

### Output

Return three things, in this order:

1. The revised text.
2. A change log, one line per edit, naming what was removed or changed and
   which pattern below it matched.
3. Any patterns you deliberately kept, each with the reason, plus any
   passages flagged because a fix needed missing facts.

### Pattern catalogue

The families below draw on the Wikipedia editors' field guide
[Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing),
described here in this skill's own words and grouping.

#### Inflated significance

- Puffed-up stakes. Ordinary facts framed as historic, pivotal,
  transformative, or of enduring legacy. A routine release "marks a new
  chapter". State what happened and stop.
- Reputation with no owner. "Widely regarded", "much discussed", "well
  known in the field", with nobody named. Name the source or delete it.
- Weasel attribution. "Experts note", "observers point out", "reports
  suggest". If the text names no one, the claim belongs to the author;
  say it plainly or cut it.
- Trailing interpretation. A present-participle clause bolted onto the
  end of a sentence to claim meaning the facts do not show: "...,
  underscoring the team's commitment to quality", "..., reflecting a
  broader shift in the industry". Usually delete the clause.
- Brochure register. Scenic, vibrant, world-class, seamless, effortless,
  cutting-edge, nestled, boasting. Replace with the plain fact or drop it.
- The stock ending. A closing paragraph that lists "challenges" and then
  pivots to a hopeful outlook ("Despite these hurdles, the future looks
  bright"). Cut it, or end on the last real point.

#### Word habits

- Model vocabulary. Words that show up far more in generated text than in
  human writing, for example: delve, tapestry, multifaceted, paramount,
  pivotal, nuanced, landscape, realm, navigate, empower, holistic,
  synergy, elevate, unlock, testament. One occurrence is fine. Several in
  a paragraph is the signal.
- Avoiding "is" and "has". "Serves as", "stands as", "acts as",
  "functions as", "boasts", "features", "offers". Most of the time "is"
  or "has" is the honest verb.
- Contrast templates used as filler. "Not just A, but B." "It isn't A,
  it's B." "A rather than B" when nobody had suggested A. Keep the
  contrast only if A is a real alternative a reader might hold.
- Padding triplets. Three adjectives or three parallel phrases where one
  would do ("fast, reliable, and scalable" about a config file). Remove
  only filler triplets. A three-item list where each item says something
  different stays.
- Synonym cycling. Calling the same thing "the tool", then "the
  solution", then "the platform", then "the offering" to avoid repeating
  a noun. Pick one name and repeat it.

#### Formatting tells

- Title Case Headings in prose that otherwise uses sentence case.
- Bold scattered for emphasis, or a bolded "Key takeaway" line.
- Bullet lists where every item opens with a bold label and a colon,
  especially when the items are really sentences that belong in a
  paragraph.
- The em dash as the default way to join clauses. One is fine; a dash in
  every sentence is a pattern. Use a comma, a colon, parentheses, or a
  full stop.
- Decorative emoji on headings or bullets.
- Tables holding content that has no rows and columns in reality.
- Curly quotes and apostrophes in plain-text contexts (commit messages,
  code comments, config files) where straight ones are expected.
- Skipped heading levels, such as a level-four heading under a level two.

#### Chat leakage

Text written to the person who asked, not to the eventual reader:

- Offers of more help ("Let me know if you'd like me to expand on this").
- Compliments on the question ("Great question!").
- Training-cutoff caveats ("As of my last update...").
- Unfilled placeholders such as `[Company Name]`, `[Year]`,
  `INSERT_URL_HERE`, or dates like `2025-XX-XX`.

Delete these. A placeholder with no value available gets flagged, not
filled with a guess.

#### Tool and citation residue

<!-- cspell:ignore oaicite citeturn iturn attributable attributableIndex ppl -->

Markers left behind when text is copied out of a chat product. These are
never style. Delete every one, and note in the change log that you did.
The list below comes from the Wikipedia page's markup subpage:

- `:contentReference[oaicite:N]{index=N}` and `[oai_citation:N‡domain]`
- `citeturn0search0`, `citeturn0news0`, `citeturn1file0`, and image runs
  like `iturn0image0turn0image1`, often wrapped in invisible
  private-use Unicode characters (search for them and remove them too).
  For other character-level cleanup, such as zero-width characters, use
  `scrub-ai-tells` if it is installed. Its script does not remove
  private-use characters, and this skill does not require it
- A bare source tally such as `+1` or `+3` glued to a site name
- JSON fragments like `({"attribution":{"attributableIndex":"3-5"}})`
- `[cite: 2, 6]` and bare numeric markers like `[1, 2]` with no matching
  reference list
- `[span_1](start_span)` and `[span_1](end_span)`
- HTML `<mark>` tags wrapping pasted text
- `grok_card` tags and `grok_render_citation_card_json`
- Lenticular brackets with daggers, such as `【85†L261-269】`
- `[attached_file:1]`, `[web:1]`, and links containing
  `ppl-ai-file-upload`
- `:::writing{variant="document" id="12345"}` wrappers
- Tracking parameters on source links: `utm_source=openai`,
  `utm_source=chatgpt.com`, `utm_source=copilot.com`,
  `referrer=grok.com`. Strip the parameter and keep the link.

If a marker stood in for a real link and the link itself is gone, keep the
claim, remove the marker, and flag the missing source.

### Restraint

- These patterns are hints, not proof. One instance means little;
  frequency and clustering are what matter. The Wikipedia page itself
  warns that automated detectors have real error rates and that people
  do about as well as a coin flip at telling machine text from human
  text. Do not accuse the author of anything.
- Keep human texture: uneven sentence lengths, deliberate fragments,
  odd but defensible word choices, a joke that lands.
- A pattern doing real work may stay. A triplet of three distinct
  findings, a bolded warning in a runbook, an em dash that sets off a
  genuine aside. List it as kept, with the reason. A rewrite that changes
  little is a valid result.
- Never promise the output will pass an AI detector. If asked, say that
  is not the goal and nobody can guarantee it.

### Worked example

Input:

> humanize this: Our new caching layer stands as a testament to the
> team's commitment to excellence — reducing p95 latency from 840 ms to
> 310 ms, showcasing our dedication to performance. It's not just faster,
> it's smarter. Experts agree this represents a pivotal shift in how we
> approach scale. Let me know if you'd like more detail!

Output:

> Our new caching layer cut p95 latency from 840 ms to 310 ms.

Change log:

- Replaced "stands as a testament to the team's commitment to
  excellence" with "cut" (avoiding "is"/"has", inflated significance).
- Removed ", showcasing our dedication to performance" (trailing
  interpretation).
- Removed "It's not just faster, it's smarter." (contrast template; the
  text gives no evidence for "smarter").
- Removed "Experts agree this represents a pivotal shift..." (weasel
  attribution, inflated significance, model vocabulary).
- Removed "Let me know if you'd like more detail!" (chat leakage).
- Replaced the em dash by restructuring the sentence (formatting tell).

Kept: both latency figures and the p95 label, unchanged. Nothing added.

## Compose mode

### Defaults

- Open with the substance. No "Exciting news!" and no "In this post we
  will explore". The first sentence should already tell the reader
  something.
- Swap vague praise for detail a reader could check: a number, a named
  component, a version, a before-and-after measurement.
- Say what you know directly. Hedge only where you are actually unsure,
  and say what the uncertainty is ("we have only tested this on Linux").
- State limits and known failure cases in plain words, not in a footnote.
- Prefer active voice and present tense. Name who does what.
- Drop filler transitions ("Moreover", "Additionally", "That said").
  Start the next point.
- No buzzword stacks ("leverage synergistic, AI-driven workflows").
- List items carry specific content. "Faster" is not a list item;
  "cold start drops from 4 s to 900 ms" is.
- Headings state a claim or name a concrete topic: "Retries hide the real
  error", not "Background".
- Show the artefact instead of asserting ease. A command, its output, a
  short code block. "It's easy to set up" persuades nobody; three lines of
  setup do.
- End with a next action or a pointer, not a recap of what the reader just
  read.

### By genre

- Technical write-up. Write as one peer to another. Evidence is code,
  logs, numbers, and links to the change. Skip the motivation the reader
  already shares.
- Argument or opinion piece. Assume the reader is skeptical and smart.
  State the claim early, give the strongest objection a fair hearing, and
  answer it.
- Step-by-step tutorial. List prerequisites up front. Every step must run
  as written. Show the expected output after any step where a reader
  could go wrong, so they can tell they are on track.

### Self-review before publishing

Ask of the draft:

- Would a person say this sentence out loud to a colleague?
- Is every claim backed by something on the page?
- Could a rival company paste this paragraph onto its own site unchanged?
- Does any line explain something the reader obviously knows?
- Is each hedge honest, or is it there to sound careful?
- Can this transition go, with the next sentence starting cold?
- Does the piece open with a feeling ("We're thrilled") instead of
  information?

### Quick substitutions

| Stiff | Plain |
| --- | --- |
| utilize | use |
| in order to | to |
| facilitate | help, let |
| commence | start |
| prior to | before |
| a number of | some, or the number |
| at this point in time | now |
| leverage (verb) | use |
| is able to | can |

### When a draft reads generic or salesy

- Add one number that matters.
- Replace "our solution" with the thing's actual name.
- Cut every superlative and every exclamation mark, then put back only
  the ones you miss.
- Try deleting the first paragraph. The piece often starts at the second.

### Compose example

Generic:

> We're excited to announce a powerful new export feature that makes it
> seamless to get your data where it needs to go!

Rewritten:

> Projects can now export to CSV and Parquet from the Share menu. Exports
> over 2 GB run in the background and email a download link when done.
> Nested comments are flattened to one row each; tell us if that loses
> something you need.
