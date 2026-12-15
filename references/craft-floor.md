# Craft floor

These are the mechanics, not the direction. Starting values: when a project already has a coherent system, keep its values and fix only how they are used. A committed direction can move any number here except the accessibility minimums.

## Spacing

- Base unit 4px. Scale: 4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128, 160.
- Space shows grouping: inside a group is tighter than between groups. Put more space above a heading than below it.
- Same thing, same size: sibling cards share one padding, and list rows share one height and gap.
- Rhythm comes from contrast between tight and generous intervals. One value repeated everywhere flattens the page.
- Padding by density: compact panels 12–16, cards 20–32, page gutters 20 (mobile) to 32–64 (desktop).
- Landing sections: 80–160 vertical on desktop, 56–80 on mobile. Vary it with the content, not one fixed value.
- No one-off values like `mt-[13px]`. An odd value that optically centres something may stay.
- Use `gap` for sibling rhythm rather than margins on children.

## Layout

- Content max width is usually 1200–1440 for marketing and fluid up to around 1600 for apps. Text columns are capped by measure, not by the container.
- Apps: sidebar 240–280, top bar 56–64, nav rows 32–36. Never squeeze an app into a narrow centred column.
- Left and right content edges stay equal. Everything sits on the grid lines.
- Long headlines align left. Centre only one or two short lines.
- On mobile, stack in reading order. Splits put text first unless the visual is the point. Nothing scrolls sideways at 320px.
- Touch targets are at least 44×44 (40×40 in dense desktop UI). Extend with a pseudo-element if the visible mark is smaller.

## Typography

**Choosing faces.** Pick type the way you'd pick an object from the product's world. Read the world for a voice: engineered, hand-made, institutional, playful, archival, industrial. Then find a face with that voice, using Google Fonts, Fontshare or a brand font.

- Use one or two families. The second needs a role only it can perform (display versus text, or mono for real code or data).
- Faces models overuse need a brief-specific reason: Inter as display, Roboto, Poppins, Montserrat, Space Grotesk, Space Mono, DM Sans, DM Serif, Plus Jakarta Sans, Outfit, Syne, Manrope, Fraunces, Playfair Display, Cormorant, Lora, Newsreader, Instrument Serif or Sans, Clash Display, Satoshi, General Sans. "Books want a serif" and "tech wants a mono" are exactly the associations to break.
- Width and optical axes are tools. A condensed or wide cut can carry the whole voice.
- Self-host or link the real font. Never use the closest installed system face. Load only the weights you use.

**Scale** (adjust per face):

| Role | Size | Line height | Notes |
|---|---|---|---|
| Meta, captions | 12–13 | 16–18 | never below 12 |
| Body | 16–18 | 1.5–1.65 | 16px floor on the web |
| Lead / subhead | 18–22 | 1.4–1.5 | secondary colour, max ~36rem |
| H3 | 20–24 | 1.25–1.3 | |
| H2 | 32–48 | 1.1–1.15 | |
| Display | 56–120 desktop, 36–56 mobile | 0.95–1.08 | use `clamp()` |

- Measure: 45–75 characters for body text. Serif body takes a little more leading.
- Tracking: 0 below 16px. Display from 40px can take −0.01 to −0.03em; never tighter than −0.04em.
- Hierarchy comes from size, colour and space before weight. Use two or three weights.
- `text-wrap: balance` on headings, `text-wrap: pretty` on body text.
- Use `font-variant-numeric: tabular-nums` for any column or changing number.
- Light text on a dark ground gets a touch more line height and tracking, and sometimes one weight step up.
- Use curly quotes, `…` and non-breaking spaces in `10&nbsp;MB`.

## Colour

**Pick a strategy first:**
- *Restrained*: neutrals tinted toward the world plus one accent. Default for Operate and Read.
- *Committed*: one saturated colour owns 30–60% of the surface.
- *Full palette*: 3–4 named roles, each owning regions.
- *Drenched*: the surface is the colour.

Persuade and Experience surfaces may take the bolder strategies, and should when the brief allows. Commit colour at page scale, as fields that own regions, rather than sprinkling accents over grey.

**Ratio:** each strategy has a default proportion; `color-system.md` maps the ratios (60/30/10, 70/20/10, 80/15/5, 50/40/10, 60/20/10/10, 90/10, monochrome) to these strategies and shows how to measure them. If the user names a ratio, it overrides the default. For ready palettes by mood, see `palettes.md`.

**Roles, not swatches:** canvas, raised surface, hairline; primary, secondary and muted text; action, focus and selection; success, warning, error and info.

- Build ramps in OKLCH. Vary lightness and drop chroma near white and black.
- Neutrals carry a slight tint of the world (warm, cool, green-grey...). Pure #808080 grey reads as unchosen.
- Hairline borders are the text colour at 6–10% opacity.
- Contrast: body text 4.5:1, large text and UI parts 3:1. Check hover, disabled, text on images and both themes.
- Never use colour as the only signal. Add a label, icon or shape.
- Dark mode is composed, not inverted. Depth comes from surface steps (lighter means higher) more than shadows. Set `color-scheme: dark`.
- Set `<meta name="theme-color">` to the page background.

## Radius

- Scale by size: tags and keycaps 4–6, buttons and inputs 6–10, cards 12–20, panels and sheets 16–28. A direction may go square or round, but consistently.
- **Concentric:** outer radius = inner radius + padding. Never put the same radius on parent and child.
- Not everything is a pill. Reserve full rounding for chips, toggles and avatars, or for when the world calls for it.

## Depth

- Light themes: shadows are soft, small, offset downwards and neutral: `0 1px 2px rgb(0 0 0 / .05)`, `0 8px 24px rgb(0 0 0 / .06)`. Layer two shadows for realism.
- Use borders for structure (dividers, inputs, selected state) and shadows for elevation.
- Images get a subtle 1px outline: `outline: 1px solid rgb(0 0 0 / .08); outline-offset: -1px` (white at .1 on dark).
- Dark buttons can take `inset 0 1px 0 rgb(255 255 255 / .12)` for a lit edge.

## Icons

- **Format: SVG only** (user rule). Inline `<svg>` with a `viewBox`, or an `.svg` file or embed in Webflow. No icon fonts, raster icons, emoji or Unicode glyphs.
- Clean the SVG before use: remove fixed `width`/`height`, inline colours, `<title>` junk and editor metadata. Colour through `currentColor` and size through CSS.
- Use one family per surface (Lucide, Phosphor, Tabler or a set from the allsvgicons connector).
- Size 16–20 beside text. Stroke 1.5 beside regular text, 2 beside semibold.
- Use `currentColor`, taking the text role's colour. Outline is the default; filled marks the active state.
- Optical alignment beats geometric: nudge play triangles and asymmetric glyphs by eye.
- Decorative icons get `aria-hidden="true"`. Icon-only buttons get `aria-label`.

## States (design every one)

- **Hover**: a colour or surface step. Interactive states get more contrast than rest.
- **Focus**: `:focus-visible` ring in the accent, 2px with 2px offset. Never `outline: none` without a replacement.
- **Active / pressed**: `scale(0.97)` on buttons.
- **Disabled**: lower contrast plus `cursor: not-allowed`, still legible.
- **Loading**: a skeleton matching the final layout, or a spinner inside the button with its label kept. "Saving…"
- **Empty**: what this is and the one action to fill it.
- **Error**: inline next to the field, naming the problem and the fix.
- **Long content**: truncate or wrap; flex children need `min-w-0`.

## Browser surfaces

Theme `::selection`, `caret-color`, scrollbars (`scrollbar-color`), `text-underline-offset` (around 0.2em) and the focus ring from the palette. Shipping browser defaults is a tell of unfinished work.

## Images and performance

- Use WebP or AVIF with explicit `width` and `height`. Load the hero with `fetchpriority="high"` and everything below the fold `loading="lazy"`.
- Preload the critical font with `font-display: swap`.
- No layout shift: reserve space for everything that loads late.

## CSS structure

Watch selector specificity. It's easy to write classes that cancel each other out, especially a type selector like `.section` fighting a component selector like `.cta`. This most often breaks padding and margin between sections. Keep section spacing on one layer (the section wrapper) and component spacing on another.

## Forms

- Visible labels (placeholders are not labels), the correct `type`, `inputmode` and `autocomplete`.
- The button says the action ("Book a table", not "Submit"). It stays enabled until the request starts.
- Errors appear inline. Focus moves to the first error on submit.
