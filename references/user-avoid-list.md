# The user's own avoid list

This file outranks every other rule in the skill except the user's words in the current request. When a rule elsewhere in the skill allows something listed here, this file wins. If a brief explicitly asks for one of these items, follow the brief.

Each entry says what to avoid and what to do instead. The "do instead" matters: without it, the model swaps in the nearest substitute.

When the user wants something on this list for one project, that is a project choice: do it there and leave this file unchanged. Add or remove entries only when the user explicitly asks for the skill to change.

Format for new entries (only when asked):

```
- **<what to avoid>** → <what to do instead>
  Why: <the user's reason, in their words>
  <!-- YYYY-MM-DD: "<exact words>" -->
```

## Entries (2026-12-15, from the user's review of recent AI-generated designs)

### Copy and typography

- **Dashes inside sentences** (em dashes and spaced en dashes used as pauses) → commas, colons, brackets or two sentences.
- **Two-word sentences** ("Fast. Simple.", "No setup.", "Just results.") → full sentences that carry a fact. A stack of fragments reads as AI rhythm.
- **Little dots between words** ("Design · Build · Launch", "Bristol · Since 2019") → a real sentence, a list with line breaks, or plain commas.
- **The word "quiet"** in page copy ("quiet confidence", "quietly powerful") → say the actual fact. This applies to the words on the page; the skill's own instructions may still use the word.
- **The word "real"** in page copy ("real results", "real people", "built for real teams") → show the proof itself and drop the adjective.
- **One italic word in the headline** (or one word in a different colour or font) → a plain headline set in one style; emphasis comes from size, layout and the words.
- **Instrument Serif** (as display or body) → choose a face from the product's world; see the type section in `craft-floor.md`.
- **Overusing eyebrows** (small labels above every heading) → no eyebrow by default. At most one on a page, and only if it carries information the heading doesn't.
- **Made-up stats** ("3x faster", "98% satisfied", "10,000+ teams") → only figures the client gives, placed in the sentence they prove; otherwise "Need content for it".

### Buttons and components

- **Arrows on every button** (→, ↗, chevrons appended to labels) → the label alone. Use an arrow only where it means "goes somewhere else", such as one external link, never as decoration on CTAs.
- **Pills above the headline** ("✨ New: …", "Introducing …", "Now in beta") → nothing. Real news becomes a plain text link in the nav or a line under the hero.
- **Sparkle icons** (✨, AI star glyphs, magic wands) → no icon, or an icon that shows what the feature actually does.
- **Pulsing green dots** ("live", "available now", "online" indicators that pulse) → no status dot. If a status is genuinely live, use a static marker with a text label.
- **Coloured left borders** on cards, quotes, alerts or callouts → a full hairline border, a background tint, a leading icon or nothing.

- **Icons in any format other than SVG** (icon fonts, PNG or JPG icons, emoji, Unicode symbols) → SVG icons: inline `<svg>` in code, or an `.svg` asset or embed in Webflow, coloured with `currentColor`.
  <!-- 2026-12-15: "the icons should be created in svgs" -->

### Layout

- **Everything in a card** → group with spacing, alignment and typography. Use a card only where the content is genuinely a separate, movable object (a product, a booking ticket). Never nest cards.
- **Three icon cards in a row** (icon + title + line, times three) → a list, a table, rows with varied sizes, one feature shown large, or a diagram. Fit the shape to the content.
- **Numbered sections** (01 / 02 / 03 markers on sections or features) → no numbers. A real step-by-step process may use a plain ordered list inside its section, but never big decorative numerals.
- **Dashes between vertically stacked paragraphs** (short rules, "—" marks or divider lines between text blocks) → separate them with spacing alone.
- **Cream backgrounds** (#F4F1EA and its relatives: ivory, parchment, beige, off-white with a yellow cast) → a ground taken from the product's world: a true neutral, a committed colour, or a dark ground chosen from the use scene.

### Effects and motion

- **Blurry glows behind the hero** (colour blobs, radial glows, aurora washes) → a flat or committed colour ground, with the hero's visual doing the work.
- **Excessive gradients** → flat colour by default. A gradient is allowed only as a subtle tonal shift within one hue, and at most once per page.
- **Dithering** (dithered images, pixel-dither textures, retro dither effects) → clean photographs, flat colour or crisp illustration.
- **Sections fading in on scroll** → content is visible and still. At most one entrance moment on the hero at page load.

## Standing rules already known

- **Invented copy on client sites** → show "Need content for it" in the slot and list it in the client queries doc.
  Why: the user does not want made-up text going to clients.
- **On an existing site, inventing new patterns before checking the Home page** → copy Home's design, layout and components first; only fill gaps from elsewhere.
  Why: the user was unhappy when a client site's inner-page cards followed the AI draft instead of the Home page (2026-12-09).
- **The same icon look on every card** → a distinct, relevant icon per card from a real icon set.
  Why: the user said identical card icons looked lazy (2026-12-09).
