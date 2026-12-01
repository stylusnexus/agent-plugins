---
name: visual-plan
description: Turn a plain-text plan, or a new request to plan some work, into an interactive visual plan document with diagrams, a file map, annotated code, open questions and, when the work has a UI, mockups or a clickable prototype. Use before multi-file, risky or UI work that is worth reviewing as a document. Runs locally by default and publishes to the hosted Plan service only on request.
metadata:
  visibility: exported
---

# Visual plan

Build a plan the user can review as a document before any code changes. The plan is rendered by the third-party `@agent-native/core` package, either from local files or through the hosted Plan service. This skill covers future work; `/visual-recap` covers work already done.

**Never deliver the plan as chat content:** no prose plan, table, ASCII art or fenced mockup in place of the Plan files or hosted plan, in either mode.

## When to use it

Use it for work that is easier to review as an artifact than as chat: UI with several states, small workflows, before/after product changes, API or data-model decisions, and larger or riskier multi-file changes.

Skip it for a trivial, unambiguous edit. Just make the edit. Never write a one-step plan or pad a small one.

## Rules that always apply

- Planning is read-only. Edit no source files until the user approves the plan.
- Every `npx` call uses the exact pin `@agent-native/core@0.200.0`. Each run executes downloaded code; the host's permission prompt is the user's approval. Bump the pin only to a release at least two weeks old, and update `SECURITY.md` when you do.
- Publish, share or change visibility only when the user explicitly asks.
- Always print the plan URL in chat. If an embedded browser is available, open it there too, as a convenience.
- If the plan looks wrong because of how the renderer draws it, fix this skill's guidance or the renderer. Never hand-edit one stored plan to hide a renderer problem.

## Pick a mode

**Local files is the default.** Use hosted mode only when the user asks to publish or share the plan.

Local mode is also required when the user asks for no database or hosted writes, offline work, privacy, or repo-owned artifacts; when `AGENT_NATIVE_PLANS_MODE=local-files` is set; or when a policy requires the user's own brand, domain or infrastructure.

### Local mode

Read context only from local files and the shell. Plan content never goes to the hosted service: use the network only for the `npx` download, the block-catalog fetch and loading the viewer page. The printed URL is the Plan web app at plan.agent-native.com. It reads the files from your localhost bridge, and the plan content is not uploaded. Do not call any hosted tool for this plan except the schema-only `get-plan-blocks`: no create, import, update, patch, feedback, export, visibility or share calls.

1. Pick the folder. Use `plans/<slug>/` if the plan should be committed; otherwise a git-ignored or temporary folder such as `.agent-native/plans/<slug>/` or `/tmp/agent-native-plans/<slug>/`.
2. Fetch the block catalog:
   `npx @agent-native/core@0.200.0 plan blocks --out plan-blocks.md`
   Add `--format schema` when you need full per-block JSON Schema and examples. If the machine is offline, author from this skill's references and rely on the check step to catch bad tags.
3. Write the files. The tool fixes these names: `plan.mdx` (frontmatter and document blocks), and optionally `canvas.mdx` (top canvas), `prototype.mdx` and `.plan-state.json`. `plan.mdx` starts with this frontmatter:

   ```yaml
   ---
   title: "<plan title>"
   brief: "<one-line summary>"
   kind: "plan"
   localOnly: true
   ---
   ```

   To generate a starter folder with this header and `.plan-state.json`, run `npx @agent-native/core@0.200.0 plan local init --title "<title>" --brief "<summary>" --kind plan --dir <plan-dir>`, then replace the placeholder body.
4. Validate: `npx @agent-native/core@0.200.0 plan local check --dir <plan-dir>`. Fix every unknown tag and missing field.

   **A pass does not prove the plan will display.** `check` is a quick offline lint, not the Plan app's full schema. In local mode, `verify` can also exit successfully while `validation.ran` is `false`: it skips the hosted validator so the source stays on this machine. Read `validation` and `warnings` in its output. For full validation without sending the source out, run a local Plan app that offers `validate-local-plan-source` and pass `--app-url http://localhost:8096`. Without one, tell the user that only the offline lint ran, and open the page to confirm it displays before calling it checked.

5. Serve: `npx @agent-native/core@0.200.0 plan local serve --dir <plan-dir> --kind plan --open`. It prints a URL and writes it to `<plan-dir>/.plan-url`. Report that URL.
   To test the bridge without a browser, run `npx @agent-native/core@0.200.0 plan local verify --dir <plan-dir> --kind plan`; it prints diagnostics, including a `bridgeUrl`, and exits.
6. Feedback arrives in chat or in files. Edit the MDX directly, serve again, and report the new URL.

Tell the user:

- The bridge URL works only on this machine.
- `.plan-url` holds a local access token. Never commit it; add it to `.gitignore` if the folder is committed.
- On macOS, Safari may block the HTTPS page from reaching the HTTP localhost bridge. Use Chrome or Chromium.
- Local mode keeps the plan off the hosted database. It does not make the language model local. Say this whenever privacy is the reason for local mode.

If a locally run Plan app reads `PLAN_LOCAL_DIR`, the route `/local-plans/<slug>` also works, but only when that app reads the same folder.

### Hosted mode

The plan must be created through the Plan MCP connector, and you return the URL it gives you. The endpoint is `https://plan.agent-native.com/_agent-native/mcp`. The connector is named `plan`; older installs call it `agent-native-plans`. Both are valid.

If the connector's tools are missing, do not fall back to writing the plan in chat. Stop and give the reconnect step below. The usual cause is a connector that failed to load, not expired auth. If a call returns `needs auth`, `Unauthorized` or `Session terminated`, stop retrying and give the same step. Never reinstall to fix auth.

| Situation | Command |
| --- | --- |
| First connection (connector and one-time browser sign-in) | `npx @agent-native/core@0.200.0 connect https://plan.agent-native.com --client all` (or a narrower `--client`) |
| Repair auth | `npx @agent-native/core@0.200.0 reconnect https://plan.agent-native.com --client codex` (or `claude-code`, or `all`). Codex users then start a new session. Claude Code users can instead run `/mcp`, choose Authenticate or Reconnect, then restart. |

Share with the narrowest visibility that works. For private or unreleased work, set it with `set-resource-visibility` before calling `share-resource`.

## Plan the work

1. **Research first.** Read the real files, the `actions/` directory and the schema. Cite real paths and symbols. For each step, say what is reused before what is new. Hand broad exploration to a subagent.
2. **Ask only what code cannot answer.** If an ambiguity would change the design, batch two to four questions in the host's ask-user tool. Otherwise state your assumptions in the plan.
3. **Pick an entry point** from the task:
   - Architecture, backend, data, refactor or API work: `create-visual-plan`, document first.
   - UI work: `create-ui-plan`.
   - The main question is how a flow feels to operate: `create-prototype-plan`.
   - Full-fidelity branded screens: `create-plan-design`.
   - A visual intake questionnaire: `create-visual-questions`, only when the user asks for one. Never run it as a warm-up.
   In local mode the same choice decides what goes in `canvas.mdx` and `prototype.mdx`.
4. **Start from an existing text plan** when there is one (pasted, in a file, or earlier in the conversation). Pass it as `planText`. Produce a standalone plan, not a memo about changes to the old one. Do not invent text the source lacked, and label any visual you inferred as inferred.
5. **Settle the expensive choices** (wire format, public IDs, data model, auth and ownership) in the plan. Define a minimal first cut and list what is deferred.
6. **Keep broad ideas broad.** Label concrete examples as examples. Open an abstract or widely shared plan with one concrete product example, usually an app state on the top canvas.
7. **Choose the top visual and write the document** using the references:
   - `references/canvas.md`: choosing canvas, prototype or neither; artboards, annotations and patches.
   - `references/wireframe.md`: wireframe HTML rules.
   - `references/document-quality.md`: the document body and block choices.
   - `references/exemplar.md`: worked examples and anti-patterns.
   Fetch the block catalog for exact tags and props (`plan blocks` locally, `get-plan-blocks` with `format: "reference"` or `"schema"` when hosted). Do not guess them.
8. **Put every unresolved decision in one place:** a single `question-form` block at the very bottom, titled "Open Questions". For a complex plan, do a last pass: decide each loose end with a reason, or add it to the form with a recommended default.
9. **Present the plan as the approval request.** Name the files and areas it touches. Do not add a separate "looks good?" question.

## Keep the plan current

- When scope changes, update the plan itself (hosted: `update-visual-plan`), not only the chat.
- Re-read the approved plan before each large step of implementation.
- Prefer `contentPatches` for edits. The ops are `patch-wireframe-html` (`blockId`, `edits: [{find, replace, all?}]`), `patch-diagram-html`, `update-block`, `replace-blocks`, `update-canvas-annotation` and `update-rich-text`.
- `content` is a full replacement, never a merge. If you must send it, read the whole plan first (`get-visual-plan` or `read-visual-plan-source`), carry every block and surface forward (`content.canvas`, `content.prototype`, each `content.canvas.frames[*].wireframe` or `legacyWireframe`), and check the result afterwards.
- For repo-friendly edits, use `patch-visual-plan-source` on the MDX source; `import-visual-plan-source` loads MDX in.
- Export (`export-visual-plan`: HTML, Markdown fallback, JSON or MDX) only when asked.
- To turn a document plan into a prototype, use `convert-visual-plan-to-prototype`. For a single style change on a design artboard element (it carries `data-design-id`), use `update-design-element-style`.

## Reviewer comments (hosted)

Call `get-plan-feedback` before editing, after the user reviews, after any pause, and before your final reply.

- Act only on comments with `resolutionTarget: agent`. Comments for `human` are for people. An `@mention` is not routing.
- Locate a comment's target by `targetNodeId` or `targetNodePath`. For a comment on prose, use `textQuote` with `contextBefore` and `contextAfter`. Only when there is no node id, rely on coordinates together with the focused screenshot, which circles the spot in red: `targetX`/`targetY` (percent within `targetSelector`/`targetKind`), then `x`/`y` (percent of the whole document), then `canvasX`/`canvasY` (board pixels). `anchorDetails` carries these together.
- If `ambiguous` is set, or a text quote matches more than one place, ask the user which one they meant.
- Threads in `detachedThreads` (or marked `detached`) lost their anchor because the content changed. Reconcile each one with the current content; never drop it.
- Report every comment you read in `consumedCommentIds`. Mark one `status: "resolved"` only if it was aimed at the agent and your change dealt with it.

## High-stakes plans

After the link is in chat, have a separate subagent review the written plan once, without new research, while the user reads. It checks for hard-to-reverse decisions left implicit or missing, steps not anchored to real files, option menus with no choice made, obvious decisions nobody made, and filler. Apply the clear fixes. Send judgment calls to the bottom form or the ask-user tool. Warn the user the plan may change while they read, and say what changed in your next reply.
