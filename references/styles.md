# Named styles catalogue

Read this when the user picks a named look (in the questionnaire or in their own words: "make it glassmorphism", "neo-brutalist", "something like Y2K"), or when you want a shared vocabulary for a direction. A style is a **vocabulary of surfaces, shapes and type**, not a direction. The direction card (SKILL.md step 2) is still required: the style decides *how* things are drawn, while the product's world still decides *what* is drawn, the palette's tint, the imagery and the signature.

## Contents
1. How styles fit the rest of the skill
2. Clean and minimal
3. Depth and tactile
4. Bold and expressive
5. Themed and crafted
6. Layout systems and themes
7. 3D approaches
8. Trend signals for 2026 (Pinterest Predicts and others)
9. Styles that conflict with the avoid list
10. How the recipes are written and tested

## 1. How styles fit the rest of the skill

- **A style the user picks is a level-1 pin** (see Order of authority in SKILL.md). Build it fully and well; don't water it down into "a hint of glass".
- **Avoid-list items that do not define the style still apply.** Picking Y2K lifts nothing about sparkle icons; picking neo-brutalism does not bring back arrows on every button. Each entry lists its collisions under *Avoid list*. When a style genuinely needs something on the avoid list, use the smallest form of it and say so in the report.
- **One surface style per page.** A layout system (bento, editorial grid) may be combined with one surface style. Two surface styles on one page read as indecision.
- **The style is not the brand.** Palette, imagery and the signature detail still come from the product's world. A neo-brutalist bakery and a neo-brutalist dev tool should not share colours.
- **Every recipe is a starting point.** Replace the sample colours with the direction card's palette, then re-run `python scripts/palette.py roles bg=... text=... accent=...`.
- Entries have an `id` used by `assets/questionnaire.json`; keep them in sync (`scripts/check_skill.py` verifies this).

Each entry gives: what defines it, where it works and where it doesn't, accessibility and performance notes, avoid-list collisions, and a CSS recipe.

## 2. Clean and minimal

### Swiss / International grid
**id** `swiss` · **Defines:** a strict 12-column grid, flush-left ragged-right type, one strong sans, big type-size contrast, hard rules instead of boxes, one signal colour. · **Good for:** corporate, architecture, museums, documentation, SaaS that wants authority. · **Not for:** playful kids' or entertainment brands. · **A11y/perf:** low risk. · **Avoid list:** none; resist adding eyebrow labels to "fill" the grid.
```css
.swiss-surface { --bg:#ffffff; --ink:#111111; --accent:#d0201a; --on-accent:#ffffff; background:var(--bg); color:var(--ink); padding:48px; }
.swiss-card { display:grid; grid-template-columns:repeat(12, minmax(0,1fr)); column-gap:16px; border-top:2px solid var(--ink); padding-top:16px; }
.swiss-card > * { grid-column:1 / span 8; }
@media (max-width:640px) { .swiss-card > * { grid-column:1 / -1; } }
.swiss-card h3 { font-size:clamp(2rem, 4vw, 3.5rem); line-height:1; letter-spacing:-0.02em; font-weight:700; margin:0 0 16px; }
.swiss-btn { justify-self:start; background:var(--accent); color:var(--on-accent); padding:12px 20px; font-weight:700; text-decoration:none; border-radius:0; margin-top:16px; }
```

### Exaggerated minimalism
**id** `exaggerated-minimal` · **Defines:** almost nothing on the page except enormous type (8–12rem), huge negative space, one accent. Loud through scale, not decoration. · **Good for:** fashion, architecture, agencies, portfolios, single-product launches. · **Not for:** catalogues, dashboards, forms. · **A11y/perf:** low risk; check that huge headings still wrap well at 360px. · **Avoid list:** keep headlines as full sentences, not two-word fragments.
```css
.exaggerated-minimal-surface { --bg:#0b0b0b; --ink:#f2f2f2; --accent:#ffd400; --on-accent:#0b0b0b; background:var(--bg); color:var(--ink); padding:96px 48px; }
.exaggerated-minimal-card h3 { font-size:clamp(3rem, 10vw, 9rem); line-height:0.9; letter-spacing:-0.04em; font-weight:800; margin:0 0 32px; text-wrap:balance; }
.exaggerated-minimal-card p { max-width:38ch; font-size:1.125rem; }
.exaggerated-minimal-btn { display:inline-block; margin-top:24px; background:var(--accent); color:var(--on-accent); padding:16px 28px; font-weight:700; text-decoration:none; }
```

### Editorial / magazine
**id** `editorial` · **Defines:** print pacing: asymmetric columns, serif or high-contrast text face, drop caps, captions, pull quotes set by scale and indent, art-directed photographs. · **Good for:** publishing, long-form, cultural institutions, studios, premium services with a story. · **Not for:** dashboards, short-form apps. · **A11y/perf:** low risk. · **Avoid list:** pull quotes never get a coloured left border; no italic word in the headline; no eyebrow above every heading.
```css
.editorial-surface { --bg:#ffffff; --ink:#161616; --accent:#a3221b; --on-accent:#ffffff; background:var(--bg); color:var(--ink); padding:56px 48px; }
.editorial-card { display:grid; grid-template-columns:minmax(0,2fr) minmax(0,1fr); column-gap:40px; align-items:start; }
.editorial-card h3 { grid-column:1 / -1; font-family:Georgia, "Times New Roman", serif; font-size:clamp(2.25rem, 5vw, 4rem); line-height:1.02; font-weight:700; margin:0 0 24px; }
.editorial-card p { font-family:Georgia, "Times New Roman", serif; font-size:1.125rem; line-height:1.6; max-width:62ch; }
.editorial-card p::first-letter { float:left; font-size:3.4em; line-height:0.82; padding:6px 10px 0 0; font-weight:700; }
.editorial-btn { align-self:end; color:var(--accent); font-weight:700; text-decoration:underline; text-underline-offset:4px; }
```

### Flat / colour-block
**id** `flat` · **Defines:** solid colour fields, no shadows or gradients, simple shapes, bold sans, sections that are whole blocks of colour. · **Good for:** apps, startups, public services, explainers, cross-platform products. · **Not for:** luxury, immersive showcases. · **A11y/perf:** low risk, fastest style. · **Avoid list:** none.
```css
.flat-surface { --bg:#1f4fd8; --ink:#ffffff; --accent:#ffd23f; --on-accent:#111111; background:var(--bg); color:var(--ink); padding:48px; }
.flat-card h3 { font-size:clamp(1.75rem, 3.5vw, 2.75rem); font-weight:800; margin:0 0 12px; }
.flat-btn { display:inline-block; margin-top:20px; background:var(--accent); color:var(--on-accent); padding:12px 22px; border-radius:4px; font-weight:700; text-decoration:none; }
```

### Japandi / soft minimal
**id** `japandi` · **Defines:** calm Japanese-Scandinavian restraint: stone and green-grey neutrals, natural wood and linen in photographs, light-weight headings, generous spacing, thin rules, slow motion. · **Good for:** interiors, furniture, wellness, hospitality, ceramics. · **Not for:** high-energy retail, gaming. · **A11y/perf:** low risk; keep body text dark enough on soft grounds. · **Avoid list:** the easy version of this look is cream and beige; use cool stone or green-grey grounds instead, and let warmth come from the photography. The word "quiet" stays out of the copy.
```css
.japandi-surface { --bg:#e9ecea; --ink:#2b2f2c; --accent:#6b4f3a; --on-accent:#ffffff; background:var(--bg); color:var(--ink); padding:64px 48px; }
.japandi-card { background:#f6f7f5; border:1px solid rgba(43,47,44,.12); border-radius:6px; padding:40px; max-width:560px; }
.japandi-card h3 { font-weight:400; font-size:clamp(1.75rem, 3vw, 2.5rem); letter-spacing:-0.01em; margin:0 0 16px; }
.japandi-btn { display:inline-block; margin-top:24px; background:var(--accent); color:var(--on-accent); padding:12px 24px; border-radius:2px; text-decoration:none; }
```

### Type-first
**id** `type-first` · **Defines:** words are the visual: oversized display type, deliberate line breaks, type as layout and image. Few or no pictures. · **Good for:** agencies, manifestos, writers, events, launches with a sharp message. · **Not for:** products that must be shown to be understood. · **A11y/perf:** low risk. · **Avoid list:** the type carries meaning; no one italic word for flavour, no two-word slogan sentences.
```css
.type-first-surface { --bg:#ffffff; --ink:#0f0f0f; --accent:#0040e0; --on-accent:#ffffff; background:var(--bg); color:var(--ink); padding:64px 48px; }
.type-first-card h3 { font-size:clamp(2.5rem, 8vw, 7rem); line-height:0.95; letter-spacing:-0.035em; font-weight:800; max-width:12ch; margin:0 0 28px; text-wrap:balance; }
.type-first-btn { display:inline-block; margin-top:20px; color:var(--accent); font-size:1.25rem; font-weight:700; text-decoration:underline; text-decoration-thickness:3px; text-underline-offset:6px; }
```

### Data-dense utilitarian
**id** `data-dense` · **Defines:** compact, information-rich screens: 13–14px UI text, tabular numbers, tight rows, hairline dividers, small controls, almost no decoration. Precision is the style. · **Good for:** expert tools, trading, ops, admin, analytics (Operate mode). · **Not for:** marketing pages. · **A11y/perf:** keep hit areas 24px or more and body text at least 13px; see `apps-dashboards.md`. · **Avoid list:** status uses static markers with labels, never pulsing dots.
```css
.data-dense-surface { --bg:#f7f8fa; --ink:#1b1f24; --accent:#0b62d6; --on-accent:#ffffff; background:var(--bg); color:var(--ink); padding:24px; font-size:13px; }
.data-dense-card { background:#ffffff; border:1px solid #d9dde3; border-radius:4px; padding:12px 14px; font-variant-numeric:tabular-nums; }
.data-dense-card h3 { font-size:14px; font-weight:600; margin:0 0 6px; }
.data-dense-btn { display:inline-flex; align-items:center; height:28px; padding:0 10px; margin-top:10px; background:var(--accent); color:var(--on-accent); border-radius:4px; font-size:13px; font-weight:600; text-decoration:none; }
```

### Material 3 Expressive
**id** `material-expressive` · **Defines:** Google's current Material: tonal colour roles from one seed, large container radii (16–28px), pill buttons, contrasting shapes, strong type scale, spring-like emphasised easing `cubic-bezier(0.2,0,0,1)`. · **Good for:** Android apps and products that should feel native to Google platforms. · **Not for:** brands that must not feel like a Google app. · **A11y/perf:** low risk. · **Avoid list:** Material's baseline seed is violet: derive the seed from the brand, never ship the default purple.
```css
.material-expressive-surface { --bg:#f4fbf8; --ink:#151d1a; --accent:#006b5b; --on-accent:#ffffff; background:var(--bg); color:var(--ink); padding:40px; }
.material-expressive-card { background:#dcefe9; border-radius:28px; padding:28px; max-width:520px; }
.material-expressive-card h3 { font-size:2rem; font-weight:600; margin:0 0 10px; }
.material-expressive-btn { display:inline-block; margin-top:18px; background:var(--accent); color:var(--on-accent); padding:12px 24px; border-radius:999px; font-weight:600; text-decoration:none; transition:transform .25s cubic-bezier(0.2,0,0,1); }
.material-expressive-btn:active { transform:scale(.97); }
```

### Paper / e-ink
**id** `paper` · **Defines:** reading-first calm: matte paper-like ground, ink-black text, serif body, no motion blur or fades, thin rules, page-like rhythm. · **Good for:** reading apps, journals, newsletters, slow-living and literary brands. · **Not for:** games, video, high-energy marketing. · **A11y/perf:** low risk, very fast. · **Avoid list:** the usual "paper" ground is cream; use a neutral or cool paper white instead.
```css
.paper-surface { --bg:#f1f2f0; --ink:#1a1a1a; --accent:#284a86; --on-accent:#ffffff; background:var(--bg); color:var(--ink); padding:56px 48px; }
.paper-card { border-top:1px solid #c9ccc7; border-bottom:1px solid #c9ccc7; padding:28px 0; max-width:640px; }
.paper-card h3 { font-family:Georgia, "Times New Roman", serif; font-size:2rem; font-weight:700; margin:0 0 12px; }
.paper-card p { font-family:Georgia, "Times New Roman", serif; font-size:1.125rem; line-height:1.65; }
.paper-btn { display:inline-block; margin-top:16px; background:var(--accent); color:var(--on-accent); padding:10px 18px; text-decoration:none; transition:none; }
```

## 3. Depth and tactile

### Glassmorphism
**id** `glass` · **Defines:** translucent frosted panels (`backdrop-filter: blur`) over a rich backdrop, a thin light edge, layered depth. The 2026 form is restrained: glass on navigation, modals and one feature panel, with opaque reading zones. · **Good for:** product launches, media, lifestyle, dashboards over imagery. · **Not for:** long reading, data-critical apps, low-end Android (blur costs frames). · **A11y/perf:** tint the panel 45–60% toward the colour opposite the text (dark tint under white text, light tint under dark text), test contrast over the *brightest* part of the backdrop, and give an opaque fallback. Clear glass with white text fails over bright photos. · **Avoid list:** the backdrop is a real photograph or product scene, never a blurry colour glow behind the hero.
```css
.glass-surface { --bg:#16324f; --ink:#ffffff; --accent:#ffb000; --on-accent:#111111; background:var(--bg) center/cover; color:var(--ink); padding:56px 48px; }
.glass-card { background:rgba(10,25,40,.55); -webkit-backdrop-filter:blur(16px) saturate(140%); backdrop-filter:blur(16px) saturate(140%); border:1px solid rgba(255,255,255,.28); border-radius:20px; padding:32px; max-width:520px; }
@supports not ((backdrop-filter:blur(1px)) or (-webkit-backdrop-filter:blur(1px))) { .glass-card { background:rgba(22,50,79,.92); } }
.glass-card h3 { font-size:2rem; margin:0 0 10px; }
.glass-btn { display:inline-block; margin-top:18px; background:var(--accent); color:var(--on-accent); padding:12px 22px; border-radius:12px; font-weight:700; text-decoration:none; }
```

### Liquid glass
**id** `liquid-glass` · **Defines:** Apple's 2025 platform material (iOS 26 onward): thicker, lens-like glass with specular edges that bends what is behind it, used for floating controls and navigation, not content. · **Good for:** Apple-platform apps and marketing that should feel native to them. · **Not for:** reading surfaces; Apple itself raised its opacity after readability complaints. · **A11y/perf:** honour reduced transparency with an opaque version; tint the glass under text as for glassmorphism. · **Avoid list:** same as glass: real backdrop, no glow blobs.
```css
.liquid-glass-surface { --bg:#123c2e; --ink:#ffffff; --accent:#ffffff; --on-accent:#123c2e; background:var(--bg) center/cover; color:var(--ink); padding:56px 48px; }
.liquid-glass-card { background:rgba(8,30,22,.5); -webkit-backdrop-filter:blur(24px) saturate(180%); backdrop-filter:blur(24px) saturate(180%); border:1px solid rgba(255,255,255,.35); border-radius:28px; padding:28px; max-width:520px; box-shadow:inset 0 1px 0 rgba(255,255,255,.55), inset 0 -1px 0 rgba(0,0,0,.18), 0 10px 28px rgba(0,0,0,.22); }
@media (prefers-reduced-transparency: reduce) { .liquid-glass-card { background:#1d4a3a; -webkit-backdrop-filter:none; backdrop-filter:none; } }
.liquid-glass-card h3 { font-size:1.75rem; margin:0 0 10px; }
.liquid-glass-btn { display:inline-block; margin-top:16px; background:var(--accent); color:var(--on-accent); padding:12px 22px; border-radius:999px; font-weight:600; text-decoration:none; }
```

### Claymorphism and gummy
**id** `clay` · **Defines:** inflated, toy-like surfaces: big radii (20–32px), soft outer shadow plus inner highlight and inner shade, chunky shapes, bouncy press. *Gummy* (Pinterest's 2026 "Gimme Gummy") is the glossier, translucent cousin: jelly-coloured fills, a bright top highlight, squishy press. · **Good for:** onboarding, education, kids, casual games, friendly consumer apps, snacks and beauty. · **Not for:** finance, legal, medical, serious B2B. · **A11y/perf:** low cost; check text contrast on the soft pastel grounds. · **Avoid list:** pastel clay is often cream; use a clear tint (mint, sky, blush) as the ground.
```css
.clay-surface { --bg:#dff3ec; --ink:#173a31; --accent:#c8401f; --on-accent:#ffffff; background:var(--bg); color:var(--ink); padding:56px 48px; }
.clay-card { background:#ffffff; border-radius:28px; padding:28px; max-width:520px; box-shadow:0 14px 28px rgba(23,58,49,.14), inset 0 -6px 0 rgba(23,58,49,.08), inset 0 4px 0 rgba(255,255,255,.9); }
.clay-card h3 { font-size:1.875rem; font-weight:800; margin:0 0 10px; }
.clay-btn { display:inline-block; margin-top:18px; background:var(--accent); color:var(--on-accent); padding:14px 26px; border-radius:999px; font-weight:800; text-decoration:none; box-shadow:inset 0 -4px 0 rgba(0,0,0,.2), inset 0 3px 0 rgba(255,255,255,.3); transition:transform .2s cubic-bezier(.34,1.56,.64,1); }
.clay-btn:active { transform:scale(.95); }
```

### Modern skeuomorphism
**id** `skeuo` · **Defines:** real-world material cues used where they help: machined metal, wood, paper, glass, leather; physical controls (knobs, switches, indicator lights) with believable light from one direction. The 2026 return is restrained and material-specific (wood for audio and hospitality, manuscript for archives, glowing natural materials for climate products). · **Good for:** audio and hardware companions, IoT, music tools, craft brands, games. · **Not for:** fast, plain productivity flows. · **A11y/perf:** textures as small SVG or CSS, not heavy images. · **Avoid list:** depth comes from tonal shifts within one hue; no multi-hue gradients.
```css
.skeuo-surface { --bg:#2a2d31; --ink:#eef0f2; --accent:#f2a33a; --on-accent:#1a1a1a; background:var(--bg); color:var(--ink); padding:56px 48px; }
.skeuo-card { background:linear-gradient(180deg, #3a3e44, #2f3338); border:1px solid #1b1d20; border-radius:14px; padding:28px; max-width:520px; box-shadow:inset 0 1px 0 rgba(255,255,255,.08), 0 2px 0 #1b1d20, 0 12px 24px rgba(0,0,0,.35); }
.skeuo-card h3 { font-size:1.75rem; margin:0 0 10px; }
.skeuo-btn { display:inline-block; margin-top:18px; color:var(--on-accent); background:linear-gradient(180deg, #f6b452, #e8952a); padding:12px 22px; border-radius:10px; font-weight:700; text-decoration:none; box-shadow:inset 0 1px 0 rgba(255,255,255,.45), 0 2px 0 #9a5d12; }
.skeuo-btn:active { transform:translateY(1px); box-shadow:inset 0 1px 0 rgba(255,255,255,.3), 0 1px 0 #9a5d12; }
```

### Soft UI / neumorphism
**id** `soft-ui` · **Defines:** surfaces extruded from the same colour as the ground, lit by paired light and dark shadows. Pure neumorphism fails contrast; the 2026 "soft UI evolution" keeps the softness but adds a faint edge, solid primary buttons and real focus rings. · **Good for:** wellness, meditation, smart-home controls, calculators, a few large controls. · **Not for:** dense apps, dark themes, low-vision users. · **A11y/perf:** high risk; never rely on the shadow alone to show a control. · **Avoid list:** none specific.
```css
.soft-ui-surface { --bg:#e4e9ee; --ink:#1f2a35; --accent:#1f5fbf; --on-accent:#ffffff; background:var(--bg); color:var(--ink); padding:56px 48px; }
.soft-ui-card { background:var(--bg); border:1px solid rgba(31,42,53,.06); border-radius:20px; padding:28px; max-width:520px; box-shadow:8px 8px 16px #c3c8cd, -8px -8px 16px #ffffff; }
.soft-ui-card h3 { font-size:1.75rem; margin:0 0 10px; }
.soft-ui-btn { display:inline-block; margin-top:18px; background:var(--accent); color:var(--on-accent); padding:12px 22px; border-radius:14px; font-weight:700; text-decoration:none; }
.soft-ui-btn:focus-visible { outline:2px solid var(--accent); outline-offset:3px; }
```

### Chrome / liquid metal
**id** `chrome` · **Defines:** mirror-like metal: neutral grey bands with sharp highlights, molten or polished forms, usually on a near-black ground. · **Good for:** fashion, music, cinematic launches, premium tech, automotive. · **Not for:** everyday utility. · **A11y/perf:** keep chrome off body text. · **Avoid list:** the metal effect is a neutral tonal band (one hue), never a rainbow or holographic gradient; one chrome object or control, not chrome everywhere.
```css
.chrome-surface { --bg:#0d0f12; --ink:#e9edf1; --accent:#d7dde3; --on-accent:#0d0f12; background:var(--bg); color:var(--ink); padding:56px 48px; }
.chrome-card { background:#15181c; border:1px solid #3a4048; border-radius:16px; padding:28px; max-width:520px; }
.chrome-card h3 { font-size:1.875rem; margin:0 0 10px; letter-spacing:-0.01em; }
.chrome-btn { display:inline-block; margin-top:18px; color:var(--on-accent); background:linear-gradient(180deg, #f4f6f8 0%, #b9c0c8 48%, #e6eaee 52%, #a3abb4 100%); padding:12px 24px; border-radius:999px; font-weight:700; text-decoration:none; box-shadow:inset 0 1px 0 #ffffff, 0 1px 0 #000000; }
```

### Aqua / glossy gel
**id** `aqua` · **Defines:** early-2000s Mac gel: candy-coloured pill buttons with a glossy top highlight, pinstripes, bright saturated icons. · **Good for:** nostalgic consumer products, music, playful utilities. · **Not for:** serious enterprise. · **A11y/perf:** the gloss must not lower label contrast. · **Avoid list:** gloss is a white highlight plus a tonal shift of the same hue; no multi-hue gradients.
```css
.aqua-surface { --bg:#eaf4fb; --ink:#10283d; --accent:#0f5aa6; --on-accent:#ffffff; background:var(--bg); color:var(--ink); padding:56px 48px; }
.aqua-card { background:#ffffff; border:1px solid #c5d9ea; border-radius:10px; padding:28px; max-width:520px; }
.aqua-card h3 { font-size:1.75rem; margin:0 0 10px; }
.aqua-btn { position:relative; display:inline-block; margin-top:18px; color:var(--on-accent); background:linear-gradient(180deg, #1d6dbd 0%, #0f5aa6 55%, #0b4a8a 100%); padding:12px 26px; border-radius:999px; font-weight:700; text-decoration:none; box-shadow:inset 0 1px 0 rgba(255,255,255,.6), 0 2px 4px rgba(16,40,61,.3); overflow:hidden; }
.aqua-btn::before { content:""; position:absolute; left:8%; right:8%; top:2px; height:45%; border-radius:999px; background:linear-gradient(180deg, rgba(255,255,255,.55), rgba(255,255,255,0)); pointer-events:none; }
```

### Dimensional layering
**id** `dimensional` · **Defines:** depth through overlap: panels stacked over images and over each other, a consistent elevation scale, offset solid layers. · **Good for:** product showcases, case studies, SaaS feature pages. · **Not for:** print-like or very dense layouts. · **A11y/perf:** low cost; keep reading order logical when things overlap. · **Avoid list:** no lift-and-shadow hover on every card (see Rulings in SKILL.md).
```css
.dimensional-surface { --bg:#f3f5f8; --ink:#16202c; --accent:#0a66c2; --on-accent:#ffffff; background:var(--bg); color:var(--ink); padding:56px 64px 72px 48px; }
.dimensional-card { background:#ffffff; border-radius:12px; padding:28px; max-width:520px; box-shadow:16px 16px 0 #d5dde8, 0 10px 30px rgba(22,32,44,.12); }
.dimensional-card h3 { font-size:1.75rem; margin:0 0 10px; }
.dimensional-btn { display:inline-block; margin-top:18px; background:var(--accent); color:var(--on-accent); padding:12px 22px; border-radius:8px; font-weight:700; text-decoration:none; }
```

### Spatial UI
**id** `spatial` · **Defines:** visionOS-style windows: large glass panels floating in depth, generous radii, big targets, gentle scale on focus. · **Good for:** spatial and AR products, immersive media, futuristic dashboards. · **Not for:** text-heavy pages. · **A11y/perf:** large targets help; blur is costly on weak devices; tint the glass under text as for glassmorphism. · **Avoid list:** real backdrop, no glows.
```css
.spatial-surface { --bg:#1d2733; --ink:#ffffff; --accent:#ffffff; --on-accent:#1d2733; background:var(--bg) center/cover; color:var(--ink); padding:56px 48px; }
.spatial-card { background:rgba(30,40,52,.55); -webkit-backdrop-filter:blur(40px) saturate(180%); backdrop-filter:blur(40px) saturate(180%); border:1px solid rgba(255,255,255,.25); border-radius:28px; padding:32px; max-width:540px; box-shadow:0 24px 48px rgba(0,0,0,.25); }
.spatial-card h3 { font-size:1.875rem; margin:0 0 10px; }
.spatial-btn { display:inline-block; margin-top:18px; background:var(--accent); color:var(--on-accent); padding:14px 26px; border-radius:999px; font-weight:600; text-decoration:none; transition:transform .2s ease-out; }
.spatial-btn:hover { transform:scale(1.04); }
```

## 4. Bold and expressive

### Neo-brutalism
**id** `neo-brutalism` · **Defines:** flat saturated fills, thick black outlines, hard offset shadows with no blur, bold type, visible structure, playful but tidy. In 2026 it is cooling as a whole-page style and lives on as an accent; when the user picks it, commit fully. · **Good for:** creative tools, Gen Z brands, indie products, events. · **Not for:** luxury, healthcare, finance. · **A11y/perf:** low risk; outlines carry the UI contrast. · **Avoid list:** no arrows on buttons and no pill above the headline: the two most common neo-brutalist clichés.
```css
.neo-brutalism-surface { --bg:#ffd84d; --ink:#111111; --accent:#ff5a36; --on-accent:#111111; --edge:#111111; background:var(--bg); color:var(--ink); padding:56px 48px; }
.neo-brutalism-card { background:#ffffff; border:3px solid var(--edge); box-shadow:6px 6px 0 var(--edge); border-radius:8px; padding:28px; max-width:520px; }
.neo-brutalism-card h3 { font-size:2rem; font-weight:900; margin:0 0 10px; }
.neo-brutalism-btn { display:inline-block; margin-top:18px; background:var(--accent); color:var(--on-accent); border:3px solid var(--edge); box-shadow:4px 4px 0 var(--edge); padding:12px 22px; font-weight:800; text-decoration:none; transition:transform .08s, box-shadow .08s; }
.neo-brutalism-btn:active { transform:translate(4px, 4px); box-shadow:0 0 0 var(--edge); }
```

### Raw brutalism / anti-design
**id** `brutalism` · **Defines:** the web's raw materials on purpose: default-looking controls, system or mono type, visible grid, blue underlined links, no radius, instant transitions, deliberately broken or "anti-grid" layout as positioning. · **Good for:** artists, studios, counter-culture brands, zines, developer culture. · **Not for:** conservative or customer-service-heavy businesses. · **A11y/perf:** low cost; "broken" layouts still need a logical reading order. · **Avoid list:** none specific.
```css
.brutalism-surface { --bg:#ffffff; --ink:#000000; --accent:#0000ee; --on-accent:#ffffff; background:var(--bg); color:var(--ink); padding:32px; font-family:ui-monospace, "Courier New", monospace; }
.brutalism-card { border:2px solid var(--ink); padding:16px; max-width:640px; }
.brutalism-card h3 { font-size:2.5rem; font-weight:700; margin:0 0 8px; text-transform:uppercase; }
.brutalism-btn { display:inline-block; margin-top:12px; background:var(--accent); color:var(--on-accent); padding:8px 12px; text-decoration:underline; transition:none; }
```

### Maximalism
**id** `maximalism` · **Defines:** "more is more": layered colour fields, pattern on pattern, big mixed type, rotated elements, ornament, dense collage of content. Pinterest's 2026 signals (FunHaus stripes, Glamoratti 80s luxury, Laced Up ornament) all point here. · **Good for:** fashion, music, food and drink, events, culture. · **Not for:** tools, government, banking. · **A11y/perf:** keep one calm reading column; check every text-on-pattern pair. · **Avoid list:** patterns are hard-edged (stripes, dots, shapes), not blurry gradients.
```css
.maximalism-surface { --bg:#0f3d2e; --ink:#fdf2e9; --accent:#ff4f9a; --on-accent:#111111; --card-bg:#ffcf3f; --card-ink:#111111; background:var(--bg) repeating-linear-gradient(90deg, rgba(255,255,255,.06) 0 24px, transparent 24px 48px); color:var(--ink); padding:64px 48px; }
.maximalism-card { background:var(--card-bg); color:var(--card-ink); border-radius:28px 0 28px 0; padding:32px; max-width:540px; transform:rotate(-1.5deg); box-shadow:12px 12px 0 var(--accent); }
.maximalism-card h3 { font-size:2.5rem; font-weight:900; line-height:1; margin:0 0 12px; }
.maximalism-btn { display:inline-block; margin-top:18px; background:#111111; color:#ffcf3f; padding:14px 24px; border-radius:999px; font-weight:800; text-decoration:none; }
```

### Memphis
**id** `memphis` · **Defines:** 1980s Memphis Group: primary and candy colours, squiggles, confetti shapes, dot and zig-zag patterns, black outlines, tilted geometric pieces. · **Good for:** youth brands, kids' learning, events, creative studios. · **Not for:** legal, medical, finance. · **A11y/perf:** low cost; keep patterns away from body text. · **Avoid list:** shapes decorate the edges of a section, not the text line.
```css
.memphis-surface { --bg:#ffffff; --ink:#1d1d1b; --accent:#ff6f59; --on-accent:#1d1d1b; --edge:#1d1d1b; background:var(--bg) radial-gradient(#1d1d1b 1.5px, transparent 1.6px) 0 0 / 22px 22px; color:var(--ink); padding:56px 48px; }
.memphis-card { background:#ffd23f; border:3px solid var(--edge); border-radius:4px; padding:28px; max-width:520px; position:relative; }
.memphis-card::after { content:""; position:absolute; right:-18px; top:-18px; width:44px; height:44px; background:#2ec4b6; border:3px solid var(--edge); border-radius:50%; }
.memphis-card h3 { font-size:2rem; font-weight:900; margin:0 0 10px; }
.memphis-btn { display:inline-block; margin-top:18px; background:var(--accent); color:var(--on-accent); border:3px solid var(--edge); padding:12px 22px; font-weight:800; text-decoration:none; }
```

### Kinetic typography
**id** `kinetic` · **Defines:** type that moves with purpose: letters or lines that assemble, swap or respond to scroll, usually in one hero statement. Common in showcase sites, rarely shipped well in production. · **Good for:** launches, agencies, events, film and music. · **Not for:** long reading, forms, data. · **A11y/perf:** high risk: honour `prefers-reduced-motion`, never animate body text, keep the final state readable at once. · **Avoid list:** no section fade-ins on scroll; the motion lives in one statement, once.
```css
.kinetic-surface { --bg:#101010; --ink:#f5f5f5; --accent:#ff7a1a; --on-accent:#101010; background:var(--bg); color:var(--ink); padding:72px 48px; overflow:hidden; }
.kinetic-card h3 { font-size:clamp(2.5rem, 7vw, 6rem); line-height:0.95; font-weight:800; margin:0 0 24px; }
.kinetic-card h3 span { display:inline-block; animation:kinetic-rise .7s cubic-bezier(.2,.7,.2,1) both; }
.kinetic-card h3 span:nth-child(2) { animation-delay:.08s; }
.kinetic-card h3 span:nth-child(3) { animation-delay:.16s; }
@keyframes kinetic-rise { from { transform:translateY(0.6em); opacity:0; } to { transform:none; opacity:1; } }
@media (prefers-reduced-motion: reduce) { .kinetic-card h3 span { animation:none; } }
.kinetic-btn { display:inline-block; background:var(--accent); color:var(--on-accent); padding:14px 26px; font-weight:800; text-decoration:none; }
```

### Sports brutalism
**id** `sports-brutalism` · **Defines:** stadium and scoreboard language: condensed uppercase type, oversized numerals, hard grid lines, team colours, ticker strips. · **Good for:** sport, fitness, betting-free fan products, events, streetwear. · **Not for:** calm services. · **A11y/perf:** condensed type needs size; keep body text normal width. · **Avoid list:** the source look often uses halftone screens; leave them out (dithering and halftone are on the user's list).
```css
.sports-brutalism-surface { --bg:#0b3d91; --ink:#ffffff; --accent:#ffcc00; --on-accent:#0b0b0b; background:var(--bg); color:var(--ink); padding:48px; }
.sports-brutalism-card { border:2px solid var(--ink); padding:24px; max-width:560px; font-variant-numeric:tabular-nums; }
.sports-brutalism-card h3 { font-size:clamp(2.5rem, 6vw, 4.5rem); line-height:0.9; font-weight:900; font-stretch:condensed; text-transform:uppercase; letter-spacing:-0.01em; margin:0 0 12px; }
.sports-brutalism-btn { display:inline-block; margin-top:16px; background:var(--accent); color:var(--on-accent); padding:12px 22px; font-weight:900; text-transform:uppercase; text-decoration:none; }
```

### Dopamine design
**id** `dopamine` · **Defines:** joyful saturated colour fields, bold contrasts between bright hues, chunky type, big friendly shapes. Flat, not glowing. · **Good for:** consumer apps, food and drink, kids, lifestyle, campaigns. · **Not for:** sombre or high-trust services. · **A11y/perf:** check every bright pair; bright-on-bright often fails. · **Avoid list:** colour is flat fields; no hue-to-hue gradients.
```css
.dopamine-surface { --bg:#ff7ab6; --ink:#1a1a1a; --accent:#0038e0; --on-accent:#ffffff; --card-bg:#ffe14d; --card-ink:#1a1a1a; background:var(--bg); color:var(--ink); padding:56px 48px; }
.dopamine-card { background:var(--card-bg); color:var(--card-ink); border-radius:28px; padding:32px; max-width:520px; }
.dopamine-card h3 { font-size:2.25rem; font-weight:900; line-height:1; margin:0 0 12px; }
.dopamine-btn { display:inline-block; margin-top:18px; background:var(--accent); color:var(--on-accent); padding:14px 26px; border-radius:999px; font-weight:800; text-decoration:none; }
```

### Superflat pop
**id** `superflat` · **Defines:** after Takashi Murakami's Superflat: no perspective, candy colours, even black outlines, cartoon motifs, sticker-like icons. · **Good for:** toys, collectibles, games, youth culture, food. · **Not for:** corporate. · **A11y/perf:** low cost. · **Avoid list:** characters and motifs are original; never copy an existing character.
```css
.superflat-surface { --bg:#ffffff; --ink:#1b1b1b; --accent:#ff4d6d; --on-accent:#1b1b1b; --edge:#1b1b1b; background:var(--bg); color:var(--ink); padding:56px 48px; }
.superflat-card { background:#bdf2d5; border:2.5px solid var(--edge); border-radius:24px; padding:28px; max-width:520px; }
.superflat-card h3 { font-size:2rem; font-weight:900; margin:0 0 10px; }
.superflat-btn { display:inline-block; margin-top:18px; background:var(--accent); color:var(--on-accent); border:2.5px solid var(--edge); border-radius:999px; padding:12px 24px; font-weight:800; text-decoration:none; }
```

### Collage / scrapbook
**id** `collage` · **Defines:** cut-out photographs, paper scraps, tape, stamps, stickers and handwritten notes layered at slight angles. Pinterest's 2026 "Pen Pals" (stamps, wax seals, letters) fits here. · **Good for:** community, culture, creators, travel, food, nostalgic brands. · **Not for:** dense tools. · **A11y/perf:** keep text on clean paper pieces; compress cut-out images. · **Avoid list:** texture comes from real photographed paper and shapes, not noise or dither overlays.
```css
.collage-surface { --bg:#e9ecef; --ink:#151515; --accent:#c8102e; --on-accent:#ffffff; background:var(--bg); color:var(--ink); padding:64px 48px; }
.collage-card { position:relative; background:#ffffff; padding:32px 28px 28px; max-width:500px; transform:rotate(-2deg); box-shadow:0 1px 0 rgba(0,0,0,.08), 0 10px 18px rgba(0,0,0,.14); }
.collage-card::before { content:""; position:absolute; top:-12px; left:40%; width:96px; height:26px; background:rgba(255,214,102,.75); transform:rotate(3deg); }
.collage-card h3 { font-size:1.875rem; font-weight:800; margin:0 0 10px; }
.collage-btn { display:inline-block; margin-top:16px; background:var(--accent); color:var(--on-accent); padding:12px 20px; font-weight:700; text-decoration:none; transform:rotate(1deg); }
```

### Bauhaus poster
**id** `bauhaus` · **Defines:** primary red, blue and yellow with black, circles, squares and triangles as layout, heavy geometric sans, hard shadows, mechanical press. · **Good for:** design-led brands, education, galleries, products that want clear personality. · **Not for:** conservative finance or healthcare. · **A11y/perf:** low cost. · **Avoid list:** none specific.
```css
.bauhaus-surface { --bg:#f0f0f0; --ink:#121212; --accent:#d02020; --on-accent:#ffffff; background:var(--bg); color:var(--ink); padding:56px 48px; }
.bauhaus-card { position:relative; background:#ffffff; border:2px solid var(--ink); box-shadow:6px 6px 0 var(--ink); padding:28px 28px 28px 96px; max-width:560px; }
.bauhaus-card::before { content:""; position:absolute; left:24px; top:28px; width:48px; height:48px; border-radius:50%; background:#1040c0; box-shadow:0 60px 0 -12px #f0c020; }
.bauhaus-card h3 { font-size:2rem; font-weight:900; text-transform:uppercase; letter-spacing:-0.02em; margin:0 0 10px; }
.bauhaus-btn { display:inline-block; margin-top:18px; background:var(--accent); color:var(--on-accent); border:2px solid var(--ink); border-radius:999px; padding:12px 24px; font-weight:800; text-decoration:none; }
.bauhaus-btn:active { transform:translate(2px, 2px); }
```

## 5. Themed and crafted

### Retro-futurism (space age)
**id** `retro-futurism` · **Defines:** the 1960s–80s idea of the future: rounded geometric type, orbit rings, starbursts, rocket and satellite forms, warm orange against night navy, chrome hairlines. · **Good for:** science, space, travel, toys, ambitious tech with a human face. · **Not for:** conservative services. · **A11y/perf:** low cost. · **Avoid list:** the synthwave sunset gradient is out (see section 9); stars are drawn shapes, not sparkle icons.
```css
.retro-futurism-surface { --bg:#0e1f3a; --ink:#f4f1ea; --accent:#ff8c1a; --on-accent:#0e1f3a; background:var(--bg); color:var(--ink); padding:56px 48px; }
.retro-futurism-card { position:relative; border:1px solid rgba(244,241,234,.3); border-radius:32px; padding:32px; max-width:540px; overflow:hidden; }
.retro-futurism-card::after { content:""; position:absolute; right:-90px; top:-90px; width:160px; height:160px; border:2px solid rgba(255,140,26,.6); border-radius:50%; }
.retro-futurism-card h3 { font-size:2.25rem; font-weight:700; letter-spacing:0.01em; margin:0 0 10px; }
.retro-futurism-btn { display:inline-block; margin-top:18px; background:var(--accent); color:var(--on-accent); padding:12px 26px; border-radius:999px; font-weight:800; text-decoration:none; }
```

### Y2K
**id** `y2k` · **Defines:** turn-of-the-millennium tech optimism: chrome and translucent plastic, bubble shapes, ice blue and hot pink, tiny UI type, glossy buttons, media-player metaphors. · **Good for:** fashion, music, Gen Z products, nostalgia campaigns. · **Not for:** B2B, health, finance. · **A11y/perf:** tiny type only for decoration; body stays 16px. · **Avoid list:** Y2K usually scatters sparkles; leave them out. Gloss is a white highlight, not a rainbow.
```css
.y2k-surface { --bg:#dfe9f5; --ink:#0d1b2a; --accent:#d4006e; --on-accent:#ffffff; background:var(--bg); color:var(--ink); padding:56px 48px; }
.y2k-card { background:linear-gradient(180deg, #ffffff, #e9eef4); border:1px solid #b8c4d2; border-radius:22px; padding:28px; max-width:520px; box-shadow:inset 0 2px 0 #ffffff, 0 6px 16px rgba(13,27,42,.12); }
.y2k-card h3 { font-size:2rem; font-weight:800; letter-spacing:-0.01em; margin:0 0 10px; }
.y2k-btn { display:inline-block; margin-top:18px; background:var(--accent); color:var(--on-accent); padding:12px 26px; border-radius:999px; font-weight:800; text-decoration:none; box-shadow:inset 0 2px 0 rgba(255,255,255,.45), 0 2px 0 #8a0047; }
```

### Cyberpunk / HUD
**id** `hud` · **Defines:** sci-fi interface language (FUI): near-black ground, thin cyan or signal lines, corner brackets, data readouts, monospace for real data, high-tech noir. · **Good for:** security, space, games, developer tools, hardware dashboards. · **Not for:** family, healthcare, public services. · **A11y/perf:** thin lines must still reach 3:1. · **Avoid list:** no blurred neon halos and no glitch or RGB-split effects; brightness comes from line colour, not glow.
```css
.hud-surface { --bg:#05080d; --ink:#d6f6ff; --accent:#00e5ff; --on-accent:#05080d; background:var(--bg); color:var(--ink); padding:56px 48px; }
.hud-card { position:relative; border:1px solid rgba(0,229,255,.45); padding:28px; max-width:540px; }
.hud-card::before, .hud-card::after { content:""; position:absolute; width:14px; height:14px; border:2px solid var(--accent); }
.hud-card::before { left:-2px; top:-2px; border-right:0; border-bottom:0; }
.hud-card::after { right:-2px; bottom:-2px; border-left:0; border-top:0; }
.hud-card h3 { font-size:1.75rem; font-weight:600; text-transform:uppercase; letter-spacing:0.06em; margin:0 0 10px; }
.hud-btn { display:inline-block; margin-top:18px; background:var(--accent); color:var(--on-accent); padding:10px 20px; font-weight:700; text-transform:uppercase; letter-spacing:0.08em; text-decoration:none; }
```

### Organic / biophilic
**id** `organic` · **Defines:** nature as structure: soft irregular shapes, plant and mineral colours, natural light in photographs, flowing section edges, humanist type. · **Good for:** wellness, sustainability, food, gardens, outdoor. · **Not for:** fintech, gaming. · **A11y/perf:** low cost. · **Avoid list:** greens and stones, not sand and cream; organic texture comes from photography, not grain overlays.
```css
.organic-surface { --bg:#e6efe8; --ink:#1f3a2c; --accent:#a8441f; --on-accent:#ffffff; background:var(--bg); color:var(--ink); padding:56px 48px; }
.organic-card { background:#f7faf7; border-radius:32px 72px 32px 72px; padding:36px; max-width:540px; }
.organic-card h3 { font-size:2rem; font-weight:600; margin:0 0 10px; }
.organic-btn { display:inline-block; margin-top:18px; background:var(--accent); color:var(--on-accent); padding:12px 24px; border-radius:999px 999px 999px 8px; font-weight:700; text-decoration:none; }
```

### Neo Deco
**id** `neo-deco` · **Defines:** Art Deco updated (a Pinterest 2026 trend): symmetry, fan arches, chevrons, stepped forms, brass or gold linework on deep emerald, black or navy, tall elegant display type. Pinterest's "Glamoratti" (80s luxury, gold, velvet) and "Operasthetic" (red and gold, drapes) are neighbours. · **Good for:** hospitality, bars, theatres, jewellery, events, premium real estate. · **Not for:** casual tech. · **A11y/perf:** thin gold lines need 3:1 on the ground. · **Avoid list:** metal is flat brass colour, not shiny multi-stop gradients.
```css
.neo-deco-surface { --bg:#0f2a23; --ink:#f1eee6; --accent:#c9a24a; --on-accent:#0f2a23; background:var(--bg); color:var(--ink); padding:64px 48px; }
.neo-deco-card { border:1px solid var(--accent); outline:1px solid var(--accent); outline-offset:6px; border-radius:200px 200px 0 0; padding:72px 36px 36px; max-width:460px; text-align:center; margin:8px; }
.neo-deco-card h3 { font-size:2rem; font-weight:500; text-transform:uppercase; letter-spacing:0.16em; margin:0 0 14px; }
.neo-deco-btn { display:inline-block; margin-top:18px; background:var(--accent); color:var(--on-accent); padding:12px 28px; font-weight:700; text-transform:uppercase; letter-spacing:0.12em; text-decoration:none; }
```

### Vintage analog
**id** `vintage-analog` · **Defines:** film photography, polaroid and slide frames, faded warm-cool colour, cassette and vinyl artefacts, typewriter or period type for small details. · **Good for:** photographers, music and vinyl, cafes, vintage fashion, film. · **Not for:** SaaS, healthcare. · **A11y/perf:** low cost. · **Avoid list:** no grain, noise or VHS-glitch overlays by default; the analog feel comes from the photographs' own grade and from framing. Grounds stay off cream (dark brown, ink or film-base grey work).
```css
.vintage-analog-surface { --bg:#2b2622; --ink:#efe6d8; --accent:#d9822b; --on-accent:#1a1410; background:var(--bg); color:var(--ink); padding:56px 48px; }
.vintage-analog-card { background:#ffffff; color:#1f1a16; padding:14px 14px 48px; max-width:420px; transform:rotate(-1deg); box-shadow:0 10px 24px rgba(0,0,0,.35); }
.vintage-analog-card h3 { font-size:1.5rem; margin:12px 4px 6px; }
.vintage-analog-card p { margin:0 4px; }
.vintage-analog-btn { display:inline-block; margin:16px 4px 0; background:var(--accent); color:var(--on-accent); padding:10px 18px; font-weight:700; text-decoration:none; }
```

### Pixel art
**id** `pixel` · **Defines:** 8- and 16-bit game language: blocky pixel display type, stepped pixel borders, limited palettes, sprite illustrations, instant state changes. · **Good for:** indie games, retro tools, playful communities. · **Not for:** corporate. · **A11y/perf:** pixel type for display only; body text in a readable face. · **Avoid list:** none specific; sprites are original.
```css
.pixel-surface { --bg:#14213d; --ink:#ffffff; --accent:#ffd400; --on-accent:#14213d; background:var(--bg); color:var(--ink); padding:56px 48px; }
.pixel-card { background:#22335a; padding:24px; max-width:520px; box-shadow:0 -4px 0 0 #ffffff, 0 4px 0 0 #ffffff, -4px 0 0 0 #ffffff, 4px 0 0 0 #ffffff; image-rendering:pixelated; }
.pixel-card h3 { font-size:1.5rem; text-transform:uppercase; letter-spacing:0.04em; margin:0 0 10px; }
.pixel-btn { display:inline-block; margin-top:18px; background:var(--accent); color:var(--on-accent); padding:10px 18px; font-weight:800; text-transform:uppercase; text-decoration:none; box-shadow:0 4px 0 0 #b39400; transition:none; }
.pixel-btn:active { transform:translateY(4px); box-shadow:none; }
```

### Hand-drawn
**id** `hand-drawn` · **Defines:** sketch lines, wobbly borders, handwritten accents, doodled SVG underlines and arrows inside illustrations, paper-like grounds; structure stays disciplined underneath. · **Good for:** education, kids, journaling, creative and craft brands, friendly onboarding. · **Not for:** precision tools, finance, medical. · **A11y/perf:** handwriting for short accents only. · **Avoid list:** doodle arrows live in illustrations, never on buttons.
```css
.hand-drawn-surface { --bg:#ffffff; --ink:#222222; --accent:#2457a6; --on-accent:#ffffff; background:var(--bg); color:var(--ink); padding:56px 48px; }
.hand-drawn-card { border:2px solid var(--ink); border-radius:255px 15px 225px 15px / 15px 225px 15px 255px; padding:32px; max-width:520px; transform:rotate(-0.6deg); }
.hand-drawn-card h3 { font-size:1.875rem; font-weight:700; margin:0 0 10px; }
.hand-drawn-btn { display:inline-block; margin-top:18px; background:var(--accent); color:var(--on-accent); border:2px solid var(--ink); border-radius:15px 225px 15px 255px / 255px 15px 225px 15px; padding:12px 22px; font-weight:700; text-decoration:none; }
```

### Academia / manuscript
**id** `academia` · **Defines:** libraries and archives: dark wood and leather grounds, brass and crimson accents, serif text, drop caps, arched images, ruled margins; the "historical manuscript" skeuomorphism (parchment, seals, ink) for archives and research. Pinterest's 2026 "Poetcore" sits here. · **Good for:** universities, archives, publishers, research and knowledge tools, literary brands. · **Not for:** playful consumer apps. · **A11y/perf:** low cost. · **Avoid list:** parchment grounds are cream; keep parchment to small inset pieces on a dark or neutral ground.
```css
.academia-surface { --bg:#1c1714; --ink:#e8dfd4; --accent:#c9a962; --on-accent:#1c1714; background:var(--bg); color:var(--ink); padding:56px 48px; }
.academia-card { background:#251e19; border:1px solid #4a3f35; border-radius:4px; padding:32px; max-width:560px; }
.academia-card h3 { font-family:Georgia, "Times New Roman", serif; font-size:2rem; font-weight:700; margin:0 0 12px; }
.academia-card p { font-family:Georgia, "Times New Roman", serif; line-height:1.65; }
.academia-card p::first-letter { float:left; font-size:3em; line-height:0.85; padding:4px 8px 0 0; color:var(--accent); }
.academia-btn { display:inline-block; margin-top:18px; background:var(--accent); color:var(--on-accent); padding:11px 22px; font-weight:700; text-decoration:none; }
```

## 6. Layout systems and themes

### Bento grid
**id** `bento` · **Defines:** a modular grid of tiles of *different* sizes, where size means importance. Held up in production through 2026; "now the default" for feature overviews. · **Good for:** feature overviews, product pages, portfolios, dashboards. · **Not for:** long text, dense tables. · **A11y/perf:** low cost; keep a logical reading order. · **Avoid list:** bento is a layout, not the whole page: one bento section at most, tiles hold real product views and numbers, never icon + title + line tiles ("three icon cards" in disguise), and the rest of the page is not cards.
```css
.bento-surface { --bg:#f4f5f7; --ink:#16181d; --accent:#0e7c66; --on-accent:#ffffff; background:var(--bg); color:var(--ink); padding:40px; }
.bento-card { display:grid; grid-template-columns:minmax(0,2fr) minmax(0,1fr); gap:12px; max-width:720px; }
.bento-card > * { background:#ffffff; border-radius:16px; padding:20px; margin:0; }
.bento-card h3 { grid-column:1 / -1; font-size:1.75rem; }
.bento-btn { display:flex; align-items:center; justify-content:center; background:var(--accent); color:var(--on-accent); font-weight:700; text-decoration:none; }
```

### Dark OLED
**id** `dark-oled` · **Defines:** true-black grounds, off-white text (not pure white, which halates), surface steps instead of shadows, one bright accent. A theme, combinable with any style that supports dark. · **Good for:** media, night-use apps, developer tools, cinema and music. · **Not for:** print-like reading in daylight. · **A11y/perf:** check disabled and muted text; very dark greys vanish on cheap screens. · **Avoid list:** no glows around elements.
```css
.dark-oled-surface { --bg:#000000; --ink:#e8e8e8; --accent:#4cc38a; --on-accent:#000000; background:var(--bg); color:var(--ink); padding:56px 48px; color-scheme:dark; }
.dark-oled-card { background:#0d0d0d; border:1px solid #1f1f1f; border-radius:14px; padding:28px; max-width:520px; }
.dark-oled-card h3 { font-size:1.75rem; margin:0 0 10px; }
.dark-oled-btn { display:inline-block; margin-top:18px; background:var(--accent); color:var(--on-accent); padding:12px 22px; border-radius:10px; font-weight:700; text-decoration:none; }
```

## 7. 3D approaches

3D is a bright moment, never wallpaper: one 3D piece per page, inside the product's world. Every option needs a still fallback (poster image) for slow devices and reduced motion. In Figma, static 3D poses (tilt, perspective, isometric, flip) are built with the `figma-3d-transforms` skill when the Figma MCP offers it (see `figma.md`).

| id | Approach | What it is | Use when | Build with | Cost |
|---|---|---|---|---|---|
| `3d-clay` | Soft clay 3D | Matte, rounded, toy-like renders in the brand palette (the 3D partner of claymorphism) | friendly onboarding, education, consumer apps | rendered images (Blender, Spline export) or `generate_image` with a tight prompt | low (images) |
| `3d-gummy` | Gummy / jelly 3D | Glossy, translucent, squishy objects (Pinterest 2026 "Gimme Gummy") | snacks, beauty, playful products | rendered images; a short looping video only if it shows the product | low to medium |
| `3d-product` | Realistic product render | Photoreal render of the actual product, lit like a studio shot | hardware, furniture, fashion, cars, packaging | real photos first; renders from the client's CAD when photos don't exist | low (images) |
| `3d-isometric` | Isometric illustration | 30-degree isometric scenes or diagrams | explaining systems, logistics, architecture, how-it-works | SVG drawn on an isometric grid, or CSS `transform: rotateX(60deg) rotateZ(-45deg)` on flat layers | very low |
| `3d-low-poly` | Low-poly | Faceted geometric models with flat shading | games, outdoor and maps, playful tech | SVG or a light glTF model | low |
| `3d-chrome` | Chrome / metal object | One reflective hero object | fashion, music, premium launches | rendered image or a small glTF with an environment map | low to medium |
| `3d-webgl` | Interactive WebGL hero | A real-time scene the visitor can rotate or play with | when the experience *is* the product (configurators, games, immersive brands) | Three.js, React Three Fiber or a Spline embed; lazy-load, cap pixel ratio at 2, pause off-screen | high (often 0.8–2 MB of script) |
| `3d-viewer` | 3D product viewer / configurator | Drag to rotate, pick materials, AR preview | e-commerce for furniture, shoes, bikes, jewellery | `<model-viewer>` web component with a poster image, or Three.js | medium to high |
| `3d-scroll` | Scroll-driven 3D | A model or camera that moves as you scroll a section | one storytelling section of a launch page | GSAP ScrollTrigger or CSS scroll-driven animations on a pinned canvas; a still version under reduced motion | high |
| `3d-css` | CSS 3D transforms | Perspective tilt, flip cards, stacked planes | small depth moments in otherwise flat pages | `perspective`, `transform-style: preserve-3d`, `rotateX/Y` | very low |

Rules for any 3D:
- It sits inside the direction: same palette, same light direction as the rest of the page.
- Never put 3D behind body text; never a spinning logo.
- No glow halos behind the object (user avoid list); ground it with a contact shadow instead.
- Measure: Lighthouse performance and a 390px render; if the page gets slow, swap to the still.

## 8. Trend signals for 2026

From Pinterest Predicts 2026 (search growth September 2024 to August 2025, as reported by Envato and NSS Magazine) and 2026 UI trend reviews. Use these as mood input for the direction, not as a style to copy.

| Signal | Visual language | Maps to |
|---|---|---|
| Gimme Gummy | jelly, rubbery, glossy, bouncy | `clay` (gummy variant), `3d-gummy` |
| Neo Deco | Art Deco remixed: chevrons, fan arches, chrome and brass | `neo-deco` |
| Glamoratti ("80s luxury" +225%) | chunky gold, velvet, sculpted shoulders | `neo-deco`, `maximalism` |
| Cool Blue ("glacier aesthetic" +35%) | icy, frosty pale blues | palette mood `cool` |
| Extra Celestial | alien-core, opalescent, holographic | `chrome`, `retro-futurism`; holographic itself conflicts (section 9) |
| Pen Pals | stamps, wax seals, letters, handwriting | `collage`, `hand-drawn` |
| FunHaus | circus stripes, theatrical and playful | `maximalism`, `dopamine` |
| Laced Up, Brooched | ornament, heirloom detail | `maximalism`, `neo-deco` |
| Poetcore | literary, academic, satchels and fountain pens | `academia`, `editorial` |
| Khaki Coded, Afrohemian | explorer neutrals; rooted textiles and woven textures | palette moods `earth`, `warm`; photography-led `organic` |
| Mystic Outlands | misty highlands, ethereal landscapes | photography direction for `organic`, `editorial` |
| Vamp Romantic | dark plum, black, gothic softness | dark grounds; plum is in the violet range, so flagged |
| Texture over flat (agency commentary) | lace, chrome, jelly, crochet, brass, marble, glass | material-led `skeuo`, `chrome`, `clay` |
| Held up in production (mid-2026 review) | bento, dark mode, design systems | `bento`, `dark-oled` |
| Over-promised (same review) | kinetic type, organic blobs, heavy WebGL | use sparingly: `kinetic`, `3d-webgl` |

## 9. Styles that conflict with the avoid list

These looks are popular but are built mostly from things on `user-avoid-list.md`. Don't offer them. If the user names one explicitly, that is a level-1 pin: build it, use the smallest form of the conflicting effect, and say in the report which avoid-list items you lifted and why.

| Style | Conflicts with |
|---|---|
| Aurora UI, gradient mesh, "Aurora evolved" | excessive gradients, blurry glows behind the hero |
| Vaporwave, synthwave sunset | gradients, neon glow, usually violet |
| Holographic / iridescent, opalescent | hue-to-hue gradients |
| Acid graphics, psychedelic | gradients, warped type, glow |
| Glitch art, chromatic aberration (RGB split) | dithering-adjacent noise, unreadable text |
| Dithering, halftone, risograph grain | dithering (user list) |
| Grunge, punk zine photocopy texture | grain and noise overlays (dithering family) |
| Millennial beige, warm minimal on cream | cream backgrounds |
| Default Material purple, "AI violet" SaaS | violet flag (anti-slop) |

## 10. How the recipes are written and tested

- Each recipe uses three classes, `.{id}-surface`, `.{id}-card` and `.{id}-btn`, so they drop into the same markup: `<div class="{id}-surface"><div class="{id}-card"><h3>…</h3><p>…</p><a class="{id}-btn" href="#">…</a></div></div>`.
- `.{id}-surface` declares `--bg`, `--ink`, `--accent` and `--on-accent`. Where a card has its own ground it also declares `--card-bg` and `--card-ink`. Where a style outlines its buttons (neo-brutalism, Memphis, Superflat), `--edge` carries the 3:1 UI contrast instead of the accent fill.
- `scripts/check_skill.py` checks every recipe: ink on bg 4.5:1 or more, on-accent on accent 4.5:1 or more, accent (or edge) on bg 3:1 or more, card ink on card bg 4.5:1 or more, no cream ground, no violet in any declared colour.
- The recipes were rendered together on one test page at 1440px before release. Re-render after editing a recipe.
- Sources: style definitions draw on the ui-ux-pro-max style database (MIT), daisyUI's 2026 UI trend pages, Smashing Magazine (December 2026) and a mid-2026 production review on DEV; see `sources.md`.
