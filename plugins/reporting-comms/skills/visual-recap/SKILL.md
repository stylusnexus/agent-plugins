---
name: visual-recap
description: Turn a pull request, branch, commit or diff into an interactive visual summary of what changed, with diagrams, a file map, API and schema summaries, annotated diffs, UI wireframes and review notes. Use after large, multi-file, schema, API or architecture changes. Runs locally by default and publishes to the hosted Plan service only on request.
metadata:
  visibility: exported
---

# Visual recap

Show reviewers what changed as a document built from the real diff. The recap is rendered by the third-party `@agent-native/core` package, either from local files or through the hosted Plan service. This skill covers work already done; `/visual-plan` covers future work.

Use it for large, multi-file, schema, API or architecture changes. Skip tiny or obvious diffs.

## Rules that always apply

- Never deliver the recap as chat content: no prose summary, table, ASCII art or fenced mockup standing in for it, in either mode.
- Every `npx` call uses the exact pin `@agent-native/core@0.200.0`. Each run executes downloaded code; the host's permission prompt is the user's approval. Bump the pin only to a release at least two weeks old, and update `SECURITY.md` when you do.
- Publish, share or change visibility only when the user explicitly asks.
- **No secrets.** Redact any credential before it reaches a block, caption or note (`sk-•••`, `<redacted>`). This covers API keys, access tokens, signing secrets, webhook URLs and values from `.env` files.
- **Ground everything.** `diff`, `data-model`, `api-endpoint` and `file-tree` content comes mechanically from the actual diff: real paths, fields, methods, before and after text. Only narrative prose is written by you. Leave out facts the diff does not show, and label any inference as inferred.

## Pick a mode

**Local files is the default.** Use hosted mode only when the user asks to publish or share. Local mode is also required when the user asks for no database or hosted writes, offline work, privacy, or repo-owned artifacts; when `AGENT_NATIVE_PLANS_MODE=local-files` is set; or when a policy requires the user's own brand, domain or infrastructure.

### Local mode

Read inputs only from local files and the shell. The block-catalog fetch is allowed because it sends no recap content. For this recap, do not call `create-visual-recap`, `create-visual-plan`, `import-visual-plan-source`, `update-visual-plan`, `patch-visual-plan-source`, `get-plan-feedback`, `export-visual-plan`, `set-resource-visibility`, or any other hosted tool. Hosted comments, sharing, screenshots, usage attachment and PR sticky comments are therefore unavailable.

1. Pick the folder: `plans/<slug>/` if it should be committed, otherwise a git-ignored or temporary folder such as `.agent-native/plans/<slug>/`.
2. Gather the change. These helpers read local files only and write nothing to a database: `npx @agent-native/core@0.200.0 recap collect-diff`, `npx @agent-native/core@0.200.0 recap scan`, and `npx @agent-native/core@0.200.0 recap build-prompt --local-files`. Run each with `--help` for its flags. `git diff`, `git log` and `gh pr diff` work too.
3. Fetch the block catalog: `npx @agent-native/core@0.200.0 plan blocks --out plan-blocks.md` (add `--format schema` for full JSON Schema and examples).
4. Write `plan.mdx`, and optionally `canvas.mdx`, `prototype.mdx` and `.plan-state.json`. `plan.mdx` starts with this frontmatter:

   ```yaml
   ---
   title: "<recap title>"
   brief: "<one-line summary>"
   kind: "recap"
   localOnly: true
   ---
   ```

   To generate a starter folder with this header and `.plan-state.json`, run `npx @agent-native/core@0.200.0 plan local init --title "<title>" --brief "<summary>" --kind recap --dir <recap-dir>`, then replace the placeholder body.
5. Validate: `npx @agent-native/core@0.200.0 plan local check --dir <recap-dir>`. Always run this before serving.

   **A pass does not prove the recap will display.** `check` is a quick offline lint, not the Plan app's full schema. In local mode, `verify` can also exit successfully while `validation.ran` is `false`: it skips the hosted validator so the source stays on this machine. Read `validation` and `warnings` in its output. For full validation without sending the source out, run a local Plan app that offers `validate-local-plan-source` and pass `--app-url http://localhost:8096`. Without one, tell the user that only the offline lint ran, and open the page to confirm it displays before calling it checked.

6. Serve: `npx @agent-native/core@0.200.0 plan local serve --dir <recap-dir> --kind recap --open`. Report the URL it prints, or the one in `<recap-dir>/.plan-url`. To test without a browser: `npx @agent-native/core@0.200.0 plan local verify --dir <recap-dir> --kind recap`.

Never invent a hosted URL, and never publish just to get a link. Tell the user:

- The bridge URL works only on this machine.
- `.plan-url` holds an access token. Never commit it.
- On macOS, Safari may block the HTTPS page from reaching the HTTP localhost bridge. Use Chrome or Chromium.
- Local mode keeps the recap off the hosted database. It does not make the language model local.
- The printed URL is the Plan web app at plan.agent-native.com. It reads the files from your localhost bridge, and the recap content is not uploaded.

A locally run Plan app that reads `PLAN_LOCAL_DIR` can open `/local-plans/<slug>`, but only when it reads the same folder.

### Hosted mode

The deliverable is a published recap created with `create-visual-recap`. Pass an existing `planId` to replace a recap in place. Return its absolute URL, read in this order: `openLink.webUrl`; else `visualUrl` in the returned `plan.mdx` frontmatter; else `url` or `path` resolved against the MCP server's own origin; else `https://plan.agent-native.com/plans/<id>`, saying the link was inferred.

The endpoint is `https://plan.agent-native.com/_agent-native/mcp`. The connector is named `plan`; older installs call it `agent-native-plans`. Both are valid; do not call the older one disconnected.

A local development Plan app only shows recaps created through its own MCP at `http://localhost:<port>/_agent-native/mcp`. Never give a localhost link for a recap created on the hosted service; it returns "Plan not found". Offer to re-create it through the local MCP instead.

If the connector's tools are missing, do not fall back to chat. Stop and give the reconnect step. The usual cause is a connector that failed to load, not auth. On `needs auth`, `Unauthorized` or `Session terminated`, stop retrying and give the same step. Never reinstall to fix auth.

| Situation | Command |
| --- | --- |
| First connection (connector and one-time browser sign-in) | `npx @agent-native/core@0.200.0 connect https://plan.agent-native.com --client all` |
| Repair auth | `npx @agent-native/core@0.200.0 reconnect https://plan.agent-native.com --client codex` (or `claude-code`, or `all`). Codex users then start a new session. Claude Code users can instead run `/mcp`, choose Authenticate or Reconnect, then restart. |

Once the user asks to publish a recap of a private repo, set visibility to the owning organization or login, never public by default. Any PR comment or handoff that carries the link must tell readers they may need to sign in with organization access.

An upstream GitHub Action can create a first recap for each PR. It does not re-run when review comments arrive, and nothing in this repo sets it up.

## Decide the scope

Invoked mid-conversation, the recap covers the whole unit of work in the thread: the implementation, follow-up fixes, tests, changesets, skill or instruction edits, generated files, and any local fixes needed to open the recap. Leave out unrelated changes that were already uncommitted before the work began. If the boundary is unclear, state your assumption or ask one short question. Updates after feedback keep the same scope unless the user narrows it.

Before writing, list the changed routes, components, popovers and dialogs, role or access states, empty and error states, and shared abstractions. Each one is either shown or deliberately left out.

## Structure

In this order:

1. **UI wireframes**, when rendered UI changed.
2. **What changed and why:** one `rich-text` block of one to three paragraphs.
3. **`data-model` and `api-endpoint` blocks** for schema or contract changes.
4. **`file-tree`** with a `change` flag on each entry.
5. A `rich-text` heading `## Key changes`, then **one horizontal `tabs` block** (default orientation, no `title`), one file per tab, each labeled with the path or a short name plus its directory.

Budgets: 3 to 8 key-change tabs; each excerpt ideally under about 150 lines; titles of about 70 characters at most; briefs of one to three sentences.

No filler blocks: no disclaimers, "still review the diff", file counts or notes on which refs were compared. Prose is only for the objective, real risks, notable decisions and grounded review notes.

## Map each change to a block

| Change | Block |
| --- | --- |
| Schema or migration | `data-model`. Each field or entity gets `change: "added" \| "modified" \| "removed" \| "renamed"`, and `was` for its old type. Add a literal SQL `diff` only when the statement itself matters. |
| API or route | `api-endpoint` with the post-change method, path, params, request and responses. Put `change` on each param and response, and on the root when the whole endpoint is added or removed. Put `was` on changed params. A removed endpoint gets `deprecated: true` plus a sentence of prose. Each example is one parseable JSON value (no comments, trailing commas or concatenated objects); give each distinct shape its own labeled example. Keep several endpoints in one column unless you are comparing a contract before and after. |
| A change that affects compatibility | A short `rich-text` note beside the block saying breaking, risky or non-breaking, paired with a split `diff`. |
| A code hunk | `diff` with `mode: "split"` (unified only for a narrow standalone hunk), `before`, `after`, `filename`, `language` and a one-line `summary`, which is required. Key files get a few `annotations` on after-side lines, or `side: "before"` for removed lines. |
| A new file or large new block | `annotated-code` with real code, `filename`, `language` and a few line notes, in the tabs like the diffs. |
| Files added, removed or renamed | `file-tree` entries with `change` (`added`, `removed`, `modified` or `renamed`), a short `note`, and a `snippet` only when it tells the reader something. |
| Architecture or data-flow shift | `diagram` with `data.html` and `data.css`, laid out in two dimensions (before and after, layers or swimlanes), using the renderer's `.diagram-*` classes and `--wf-*` tokens, with no fonts or literal colors. `mermaid` also works. Never use `diagram` for UI. |
| Narrative | `rich-text`, the only block you write freely. |

To compare old and new, use a `diff` for code, or a `columns` block with one nested block per side, titled `Before` and `After`. Do not fake the layout in `custom-html` or stack two data models and call that a comparison. Keep `columns` for comparisons, not for squeezing endpoint lists together.

`checklist` items need `id` and `label`. `question-form` questions need `id`, `title` and `mode` (`single`, `multi` or `freeform`); options need `id` and `label`; `recommended: true` marks the default; a write-in field is added automatically, so never add "Other" (set `allowOther: false` to remove it).

## UI changes need wireframes

Any change to layout, density, state, controls, navigation, menus, dialogs or design tokens requires wireframes. Follow `references/wireframe.md` in full.

- Cover the entry surface, the surface the interaction opens or changes, the resulting state, and role or access variants (as a matrix, paired wireframes or a labeled sequence).
- A UI-heavy change shows at least entry, interaction and result. Add states for tabs, role controls, visibility, invite and manage flows, destructive actions, and empty and error states as the diff touches them.
- Choose a before/after pair, an after-only frame for a purely additive change, or an ordered sequence for flows and responsive behavior.
- Small surfaces use their own `surface` (`popover`, `panel`) and show only that surface, unless its placement is the change.
- Ground each frame in real component names, paths and labels. Note any pixel detail you inferred in a caption or annotation.
- Use the standard `WireframeBlock` with a `<Screen>`. HTML wireframes are best when placement matters. Leave `renderMode` unset or `wireframe`.
- If you have a browser tool, render the recap and look at the image before sharing (not a text match). Fix overlap and import again. If you have none, as in CI, say so in the handoff.

## MDX facts

Check these against the block catalog, which wins on any conflict.

- Every block needs an `id` unique within the recap. All blocks accept optional `summary` and `editable`. Blocks have no `title`; put a `rich-text` `###` heading above instead.
- Capitalized block components must be self-closing or explicitly closed. A dangling opening tag breaks the import.
- Exact tag names: `Endpoint` (not ApiEndpoint), `Json` (not JsonExplorer), `TabsBlock` (not Tabs), `WireframeBlock`, `Screen`, `Diagram`, `Mermaid`, `RichText`, `DataModel`, `Diff`. An unknown capitalized tag fails with "Unknown plan block". Lowercase HTML inside prose is fine.
- `Endpoint`: the description is its MDX children; a WebSocket upgrade uses `method="GET"`; each `example` is a JSON string.
- `TabsBlock`: one `tabs={[...]}` JSON prop holding nested blocks. There is no `<Tab>` element.
- `WireframeBlock`: its body is one `<Screen surface ... html=... />`. `html` is a single-quoted string or a static template literal, never a variable.
- `Diagram`: one `data={{ html?, css?, nodes?, edges?, ... }}` prop, with `html` or at least one node. `Mermaid` is a separate block with a `source` prop.

## Reviewer comments (hosted)

Reviewers comment on the published recap. Call `get-plan-feedback` before editing and before your final reply, then update with `create-visual-recap` and the same `planId`, or with `update-visual-plan` patches.

- Act only on comments with `resolutionTarget: agent`. An `@mention` is not routing.
- Locate a comment's target by `targetNodeId` or `targetNodePath`. For a comment on prose, use `textQuote` with `contextBefore` and `contextAfter`. Only when there is no node id, rely on coordinates together with the focused screenshot, which circles the spot in red: `targetX`/`targetY` (percent within `targetSelector`/`targetKind`), then `x`/`y` (percent of the whole document), then `canvasX`/`canvasY` (board pixels). `anchorDetails` carries these together. Design elements carry `data-design-id`.
- If `ambiguous` is set, or a quote matches more than one place, ask which one the reviewer meant.
- Reconcile each thread in `detachedThreads` (or marked `detached`) with the current content. Never drop one.
- Report every comment you read in `consumedCommentIds`. Mark one `status: "resolved"` only if it was aimed at the agent and your change dealt with it.

## Report

Put the absolute recap URL in your final reply. Open it in an in-app browser when one is available. You may mention the local `plans/<slug>/plan.mdx` path, but only after the URL.
