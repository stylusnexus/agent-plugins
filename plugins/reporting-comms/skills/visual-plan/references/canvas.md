# Top canvas and prototype

The top of a plan can hold a canvas (a board of artboards), a prototype (clickable states), both (shown as tabs), or nothing. Decide this before writing anything.

## Choose the surface

| The work is mostly... | Top of the plan |
| --- | --- |
| Architecture, backend, migration, copy-only | Nothing. Put each diagram inline beside the claim it supports. |
| Static screens, before/after, component states, a small popover | Canvas only |
| A multi-step flow: wizard, approval, navigation between screens | Canvas plus prototype (`content.prototype`) |
| "How does it feel to operate?" is the main question | Prototype first |

- The canvas and prototype use the same screen IDs, labels and statuses.
- Do not put architecture, file, API or data-flow diagrams on the top canvas unless the user asks. Those belong in the document.
- Loading and skeleton states stay on the canvas, not in the document.

## Screens

- A product screen shows only the product. Explanations go in annotations, a separate diagram, or the document, never as text inside the mockup.
- Match the existing app's shell and density. Secondary surfaces (menus, dialogs, side panels) get their own states.
- Every artboard needs a body: inline `html`, or a `blockId` that points at an existing `wireframe` or `legacy-wireframe` block in the document. If you delete that block, move its data inline on the artboard first.
- Write wireframe HTML by the rules in `wireframe.md` in this folder.

## Placement

- The artboard's `surface` sets its size. Never set artboard width, height or coordinates inside the HTML.
- You may set board-level `x`/`y` on artboards to form lanes. Put wide surfaces (`desktop`, `browser`) and compact ones (`mobile`, `popover`, `panel`) in separate lanes.
- Leave at least 96px between frames, plus room for annotations.
- Draw connectors only between adjacent steps of a real sequence.
- Check the board at default zoom. Move any frames that overlap.

## Annotations

- An annotation is plain text: an optional heading, a sentence, or a few bullets. No boxes or shadows.
- Anchor it to a frame with `targetId` and `placement` (`top`, `right`, `bottom` or `left`). Leave `type` unset or set it to `note`.
- The `callout`, `text` and `arrow` types and free `x`/`y` points are for deliberate freehand markup only. An arrow must have a single, identifiable control as its target.

## File form

In local mode the canvas lives in `canvas.mdx` and the prototype in `prototype.mdx`, next to `plan.mdx`. The canvas tags are `<DesignBoard>`, `<Section>`, `<Artboard>`, `<Screen>`, `<Annotation>` and `<Connector>`. JSON is the runtime model; MDX is the file form you author and export. Fetch the exact props from the block catalog (`plan blocks` or `get-plan-blocks`) instead of guessing them.

Older plans may contain kit-tree `screen` arrays of `{ el, ... }` objects or coordinate regions. They still render. Do not author new ones.

## Patching

Change an existing canvas with `contentPatches` instead of a full `content` replacement:

- `patch-wireframe-html` with `blockId` and `edits: [{find, replace, all?}]` for a change inside one screen.
- `update-canvas-annotation` for a note.
- `update-block` or `replace-blocks` for artboard and block changes.

Read the current plan (`get-visual-plan`) before patching so each `find` matches real text.
