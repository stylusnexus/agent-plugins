# Plan document quality bar

The document body should read like an implementation plan a senior engineer would hand a colleague, not a pitch.

## Required content

1. **Objective** in one or two sentences.
2. **Definition of done** the reader can check.
3. **Scope and non-goals.**
4. **Approach**, with each decision and the reason for it. Settle the choices that are expensive to reverse (wire format, public IDs, data model, auth and ownership).
5. **Ordered steps.** Each cites real files, symbols or data shapes, and says what is reused before what is new.
6. **Risks**, each with what would show it is happening.
7. **Verification**, naming commands and paths. When the work touches UI, files, sync, providers or browsers, include at least one realistic end-to-end check.
8. **Open Questions**: at most one `question-form` block, at the very bottom; leave it out when nothing is undecided.

## Tone and framing

- No marketing styling (hero sections, gradients, logos, slogans, value propositions) unless the user asks.
- The plan stands alone. No "as discussed above", "per your message" or "unlike the previous draft".
- State what the plan does, not what it avoids.
- The top visuals and the document never repeat each other. In a UI plan the screens live on the canvas or prototype and the document carries the technical depth. In an architecture plan the document carries inline diagrams and data models next to each recommendation, with file evidence.

## Choosing blocks

Fetch the block catalog at run time for exact tags and props. Use it like this:

| Need | Block |
| --- | --- |
| Prose | `rich-text` |
| Explaining a key file | `annotated-code`, with `annotations: { lines: "12" \| "12-18", label?, note }` and a few notes per file. Group several files in one vertical `tabs` block. If the code does not exist yet, show a stub of its shape. |
| A trivial snippet | `code` |
| A settled decision | Prose, or a `callout` with `tone="decision"`; add a `columns` comparison if it helps |
| An open either/or | A `single` question in the bottom `question-form`, with `recommended: true` on the default |
| A side-by-side comparison | `columns`, with nested blocks |
| Two-dimensional relationships | `diagram` (see below) |
| Other structure | `tabs`, `table`, `checklist`, `callout`, `data-model`, `api-endpoint`, `diff`, `file-tree` |
| A bounded one-off fragment | `custom-html`, one fragment, never `html`/`head`/`body`/`script`, and never a UI mockup |

Do not author `code-tabs` or `implementation-map`; they are legacy.

### Diagrams

- Prefer `data.html` plus `data.css` built from the renderer classes `.diagram-panel`, `.diagram-card`, `.diagram-node`, `.diagram-box`, `.diagram-pill`, `.diagram-muted` and `[data-rough]`, colored only with `--wf-*` tokens. No fonts, no literal colors.
- Lay things out in two dimensions (layers, lanes, grids) rather than a long left-to-right chain. Make sure no labels overlap.
- Use `nodes`/`edges` only for tiny or strictly sequential cases.
- For a small change, use a `patch-diagram-html` find/replace.

### Question forms and checklists

- Each question needs `id`, `title` and `mode` (`single`, `multi` or `freeform`).
- Each option needs `id` and `label`. Mark the default with `recommended: true`.
- A write-in field is added automatically; never add an "Other" option. Set `allowOther: false` to remove it.
- Add a `wireframe` or `diagram` preview to an option only if that picture is not already on the canvas.
- Each `checklist` item needs `id` and `label`.
- Copy the catalog's examples for these two blocks exactly.

## Before handoff

Open the rendered plan and fix overlap, stray whitespace, clipped text, controls that suggest the wrong behavior, weak contrast, and diagrams you cannot read at default zoom.
