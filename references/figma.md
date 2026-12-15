# Designing in Figma

Read this when the build target is **Figma** (a design file) or **Figma, then code**. The design thinking is the same as for code (world, direction card, craft floor, avoid list); only the medium changes. The Figma MCP server does the drawing, and its own skills hold the API rules. This file says how to drive them for this skill's output and what to check.

Facts here were taken from the Figma MCP's skills (`figma-use`, `figma-generate-design`, `figma-create-new-file`) as served in December 2026. If the server's skills say something different, theirs wins: they describe the live API.

## 1. Load the Figma skills first

The Figma MCP requires its skills before certain tools. Prefer the Figma plugin's own skills if they are installed (`/figma-use`, `/figma-generate-design`...); otherwise read them as MCP resources with `ReadMcpResourceTool` (server `figma`):

| Before... | Read |
|---|---|
| any `use_figma` call | `skill://figma/figma-use/SKILL.md` (mandatory) |
| building a screen, page or section | `skill://figma/figma-generate-design/SKILL.md` (mandatory alongside figma-use for visible changes) |
| building variables, tokens, components or a library | `skill://figma/figma-generate-library/SKILL.md` |
| `create_new_file` | `skill://figma/figma-create-new-file/SKILL.md` |
| tilt, perspective, isometric or other static 3D poses | `skill://figma/figma-3d-transforms/SKILL.md` (when the server lists it) |
| `get_design_context` (Figma to code) | `skill://figma/figma-design-to-code/SKILL.md` |

Every `use_figma` call passes `skillNames` naming the skills used; skills read as MCP resources are prefixed `resource:` (for example `resource:figma-use,resource:figma-generate-design`). If the Figma tools are deferred, load their schemas in one `ToolSearch` call with `select:`.

## 2. The file

- **The user gave a link**: take the `fileKey` from `figma.com/design/:fileKey/...` (for a branch URL use the branch key; convert `node-id=1-2` to `1:2`).
- **A new file is needed**: ask the user before creating it. Then follow `figma-create-new-file`: call `whoami`; with one plan use its key as `planKey`; with several, ask which; `editorType` is design. Call `create_new_file` with `fileName`, `planKey` and `editorType`, and use the returned file key.
- Then call `create_session` with the `fileKey` and a short description, and pass the returned `sessionId` on every later call that accepts it.

## 3. Direction first, then foundations

The direction card is approved before anything is drawn (SKILL.md step 2). Then translate it into Figma foundations, after inspecting the file for existing pages, variables, styles and components (match what's there):

| Direction card | Figma |
|---|---|
| Palette roles (bg, surface, text, muted, accent, on-accent, border...) | a colour variable collection named by role (`color/bg`, `color/text`, `color/accent`...). Add Light and Dark modes if the design has both. Set each variable's `scopes` explicitly (for example `FRAME_FILL` and `SHAPE_FILL` for grounds, `TEXT_FILL` for text); the figma-use skill's variable-patterns reference (served by the Figma MCP) has the full list |
| Spacing scale and radii from `craft-floor.md` | number variables (`space/…`, `radius/…`) with explicit scopes (`GAP` for spacing) |
| Type: display face, text face, scale | text styles for each role (display, h1–h3, body, small, label). Check the face exists with `figma.listAvailableFontsAsync()` and never guess style names ("SemiBold" vs "Semi Bold"). If the chosen face isn't available, tell the user; don't silently swap it |
| Depth (only if the direction uses it) | effect styles (one or two shadows) |
| Signature detail, buttons, cards, nav items | local components, built once and placed as instances |

Plugin API rules that bite often (all from `figma-use`): colours are 0–1 per channel, so convert hex by dividing by 255; a paint's `color` has no alpha (opacity goes on the paint); fills are arrays you replace, not mutate; load a font and `await` it before any text change; switch pages only with `await figma.setCurrentPageAsync(page)`; return every created node ID.

```js
// hex "#1c352d" → Figma paint
const hex = "1c352d";
const color = { r: parseInt(hex.slice(0, 2), 16) / 255, g: parseInt(hex.slice(2, 4), 16) / 255, b: parseInt(hex.slice(4, 6), 16) / 255 };
const paint = { type: "SOLID", color };
```

## 4. Build the screens

Follow `figma-generate-design`:
- Create one **wrapper frame** per screen with auto-layout (1440 wide for desktop; add a 390-wide frame for mobile), positioned clear of existing content, and build every section *inside* it. Moving nodes between calls fails silently.
- Use auto-layout for related children; set `FILL` and `HUG` only after a child is appended to its auto-layout parent.
- Bind colours and spacing to the variables from step 3 instead of hard-coding values.
- **Componentize on the first pass**: anything that repeats (buttons, cards, list rows, nav items) is a component with instances.
- Use the client's real copy; empty slots read "Need content for it", exactly as on a coded site.

## 5. Icons and images

- **Icons are SVG** (the user's rule) and are imported, never redrawn. Get the SVG from the allsvgicons connector (`get_icon`) or the project's own set, then `figma.createNodeFromSvg(svgString)`. The SVG must include a `viewBox` and explicit `width` and `height`; `resize()` the node to the slot (16, 20 or 24). `currentColor` imports as **black**: put the real colour into the SVG string before importing, or bind the vector's fills or strokes to a colour variable. Never build icons from rotated lines and rectangles: they break.
- Figma's own skill routes *new* artwork to `generate_vector_illustration`, which uses Figma AI credits. Use it only for bespoke illustrations no icon set covers, tell the user credits were used, and keep the result a vector.
- **Images**: the Plugin API cannot fetch image URLs. Options, in order: images already in the file; a `generate_figma_design` capture of a built web page (its image fills can be reused by `imageHash`); `upload_assets` for a photo you downloaded (read the tool's description before using it); `generate_image` (Figma AI credits; say so). For a web page that already exists in code and has content images, the `generate_figma_design` capture is mandatory per `figma-generate-design`.
- Never place a screenshot of the whole UI as the design. The deliverable is editable layers.

## 6. Verify

- After composing, take **one** screenshot of the wrapper (`await node.screenshot()` inside `use_figma`, or `get_screenshot`). Look for clipped text, overlaps, leftover placeholder text ("Title", "Button") and blank image frames. Fix with targeted edits, then take one more screenshot.
- **Assert the font family** in the rendered text. A successful load of the wrong font is still a failure.
- Run this skill's final checklist on the screenshot, including the user's avoid list line by line, and `palette.py` on the colour variables.
- If a Figma tool result needed a workaround, call `send_feedback` once with a sentence on the problem and the fix (the server asks for this).

## 7. Figma, then code

When the user wants the design approved in Figma before it is coded:
1. Build in Figma as above and share the file link with the direction card.
2. After approval, build the code from the same tokens: the variable names become CSS custom properties, the text styles become the type scale, the components become code components.
3. To read the Figma design back while coding, load `figma-design-to-code` before calling `get_design_context`, and treat its output as a reference to adapt, not final code.
4. Render the coded page with Playwright and compare it with the Figma screenshot.

## 8. Code, then Figma

When a coded page exists and the user wants it in Figma, follow `figma-generate-design`'s parallel workflow: capture the running page with `generate_figma_design` into the target file *and* rebuild it with `use_figma` from components and variables, then match the rebuild to the capture, move the images across, and delete the capture.
