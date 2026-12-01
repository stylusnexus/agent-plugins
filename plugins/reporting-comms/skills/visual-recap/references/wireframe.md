# Wireframe authoring rules

Shared by `visual-plan` and `visual-recap`. Both skills keep a byte-identical copy of this file so either one works when installed alone.

A wireframe is a low-fidelity HTML fragment that the Plan renderer draws inside a sized frame with a hand-sketched overlay. The renderer owns fonts, colors, frame size and the sketch look. The fragment owns structure and real product content.

## Data shape

- A wireframe is `surface` plus `html` (a fragment, not a page).
- `surface` is one of `browser`, `desktop`, `mobile`, `popover`, `panel`. It sets the frame size; pick the footprint the real UI has.
- `skeleton: true` marks a loading-state frame.
- Leave `renderMode` unset or set it to `wireframe`. `design` turns the sketch overlay off; use it only when the user asked for full-fidelity design.

## Never put these in `html`

- `<html>`, `<body>`, `<script>`, `<style>`.
- `font-family`, or any literal color (hex, `rgb()`, `hsl()`).
- Width, height or position of the frame itself.
- Decorative shadows (`box-shadow`, `drop-shadow`, `shadow-*` classes), unless the real UI has one and the plan depends on it.

## What the renderer gives you

- Bare elements are styled automatically: headings, `p`, `button`, `input` (checkboxes too), `a`, `hr`, `small`.
- Helper classes: `.wf-card`, `.wf-box`, `.wf-pill`, `.wf-chip`, `.wf-muted`, and the `.accent` modifier. Mark the primary button with `button.primary` or `[data-primary]`. Size icons with `.wf-icon`.
- Icons: an empty element with `data-icon="<name>"` and an `aria-label`. Supported names: `mail`/`email`, `lock`/`password`, `search`, `plus`/`add`, `x`/`close`, `check`, `chevronDown`, `chevronUp`, `chevronLeft`, `chevronRight`, `dots`/`more`, `chevron`/`caret`/`dropdown`, `user`, `settings`, `calendar`, `bell`, `send`, `edit`, `arrowLeft`, `arrowRight`. Never type an icon name as visible text.
- Color tokens, for the rare inline style that needs one: `--wf-ink`, `--wf-muted`, `--wf-line`, `--wf-paper`, `--wf-card`, `--wf-accent`, `--wf-accent-fg`, `--wf-accent-soft`, `--wf-warn`, `--wf-ok`, `--wf-radius`.

## Layout

- Lay out with inline flex or grid, `gap`, and `min-width:0` on flex children. Do not position with negative margins or `position:absolute`, and do not give children fixed widths.
- The root element gets 14 to 16px of padding, `box-sizing:border-box` and `height:100%`.
- Fill the frame top to bottom. A sidebar nav gets `flex:1` so it reaches the bottom.
- Header, toolbar and tab bars run the full width, with a `flex:1` spacer before the trailing actions. Keep that spacer in both the before and the after state.
- A bottom bar stays pinned: make the frame a full-height flex column, give the body `flex:1`, and put the bar last (or give it `margin-top:auto`).
- One-line rows (toolbars, tabs, breadcrumbs, chips, file names) get `white-space:nowrap` plus ellipsis or clipping, so they never wrap into a second line.
- Keep labels short.

## Content

- Use the screen's real labels, counts, dates and names, read from the code or the running app. No lorem ipsum and no grey placeholder bars, except in a skeleton.
- A skeleton frame sets `skeleton: true` and uses text-free `div` blocks filled with `var(--wf-line)`.
- Draw the footprint the UI really has. Do not add a mobile twin to every desktop frame by habit.
- Small surfaces (popover, panel, menu, dialog) show their real chrome. Show the full page once for placement, then a separate focused frame of just the small surface at its own `surface` type.

## Changing an existing screen

- Reproduce the current layout first, then change only the delta. One annotation explains the change.
- Before and after frames use the same size, padding and density. Keep every unchanged control. Put a new control where the code will actually put it.
- State names (`Before`, `After`, `Empty`, `Error`) go in the `label` of a `columns` column when the pair sits in the document body, or in the canvas frame label. Never write the state name inside the HTML.
- `columns` stacks `desktop` and `browser` frames vertically on its own and keeps narrow surfaces side by side. Do not stack them by hand.

## Editing and building from a wireframe

- To change a stored wireframe, read its current HTML first (`get-visual-plan`), then apply a `patch-wireframe-html` find/replace. Do not regenerate the whole fragment for a small change.
- Before turning a mockup into code, classify each frame as a full app shell, a route body, or a single component. Reuse the app's existing shell and auth components instead of rebuilding what the frame shows around the change.

## Example

A popover for scheduling a recurring report export, with real field labels and the primary action last:

```html
<div style="display:flex;flex-direction:column;gap:12px;padding:16px;box-sizing:border-box;height:100%">
  <div style="display:flex;align-items:center;gap:8px">
    <span data-icon="calendar" class="wf-icon" aria-label="Schedule"></span>
    <h4 style="margin:0">Schedule export</h4>
    <span style="flex:1"></span>
    <button aria-label="Close"><span data-icon="close" class="wf-icon" aria-label="Close"></span></button>
  </div>
  <label style="display:flex;flex-direction:column;gap:4px"><small>Report</small><input value="Monthly revenue by region"></label>
  <div style="display:flex;gap:8px">
    <span class="wf-chip accent">Weekly</span>
    <span class="wf-chip">Monthly</span>
    <span class="wf-chip">Quarterly</span>
  </div>
  <label style="display:flex;align-items:center;gap:8px"><input type="checkbox" checked><span>Email CSV to finance-ops</span></label>
  <p class="wf-muted" style="margin:0">Next run: Mon 7 Dec, 06:00 UTC</p>
  <div style="display:flex;gap:8px;margin-top:auto">
    <span style="flex:1"></span>
    <button>Cancel</button>
    <button class="primary">Save schedule</button>
  </div>
</div>
```

Use it with `surface: popover`. On a canvas, pair it with one full-page frame that shows where the popover opens.
