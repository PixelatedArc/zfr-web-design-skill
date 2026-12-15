# Anti-slop catalogue

Each line pairs a tell with its fix. One tell alone proves little; a cluster is what reads as AI-made. When auditing, list every tell you find with where it lives, then fix them layer by layer.

These looks are not forbidden. A brief can earn any of them. They are defaults: things that appear whatever the subject. If the brief didn't ask for one, don't spend your freedom on it.

## The current AI looks (calibration)

Generated design today clusters around a few looks, whatever the subject. If your page lands in one without being asked, the direction step failed. If the user picked one (for example neo-brutalism or a bento layout in the questionnaire), it is the style, not a tell: keep its defining features and check the rest of the avoid list as usual.

1. **The SaaS kit.** Purple-to-blue gradient, glowing blobs, centered hero, a pill badge "✨ Introducing…", three equal icon cards, a logo strip, Inter everywhere.
2. **Warm editorial.** Cream background (around #F4F1EA), high-contrast serif display with one italic word, terracotta or clay accent (around #D97757).
3. **Dark tech.** Near-black (#0B0B0B, #111) with one acid-green, lime or vermilion accent, glowing edges, mono labels.
4. **Broadsheet.** Hairline rules, zero radius, dense newspaper columns, small tracked uppercase mono labels.
5. **Neo-brutalist.** Flat saturated fills, thick black borders, hard offset shadows (`4px 4px 0`), heavy condensed type.
6. **Bento everything.** Every section a grid of rounded tiles with the same radius and the same soft shadow.

A warm, bookish or child-facing subject does not make cream-and-serif right. That is the default wearing the subject's clothes. Look at the world's saturated materials instead: book cloth, thread, jackets, endpapers, toys, signage.

## Surfaces and colour
- Hue-to-hue gradients on backgrounds, buttons and cards → a flat surface, or a tonal shift within one hue
- Gradient text → solid colour, with hierarchy from size
- Coloured glows and zero-offset halos → depth from surface steps, hairlines or soft offset shadows
- Blurred colour blobs, orbs and radial washes behind content → remove; let one real visual carry the colour
- Glassmorphism as decoration → a plain raised surface
- Neon borders → hairlines at 6–10% of the text colour
- A coloured bar down one side of a rounded card → a full border, a tint or a leading icon
- Every element highlighted → one accent, a few percent of the screen
- Grey text on a coloured surface → secondary text tinted from that surface's hue
- Pure #000 and #fff everywhere, or a near-black standing in for black → a ramp tinted toward the world

## Layout
- Everything stacked and centered → asymmetric composition, a split with a real visual, or text over a large product view
- Hero = headline + subhead + two buttons + mockup, by reflex → open with the most characteristic thing in the product's world
- The hero-metric template (big number, small label, three stats, accent) → numbers inside the sentences they prove
- Same-size icon + title + text cards as the page structure → fewer items, varied sizes, or a list, table, timeline or diagram that fits the content
- Cards nested inside cards → proximity and spacing instead of boxes
- Every section shaped eyebrow → heading → lede → cards → shape each one from the question the visitor has there
- Section numbers 01/02/03 → remove (user rule: never, even for sequences; steps use a plain ordered list)
- A logo strip of made-up companies → remove, or the client's real logos
- Equal widths everywhere → give the grid rhythm: one lead and smaller supports
- A dead empty band in the first viewport → compose the viewport as one picture

## Type
- Inter, Roboto or a system sans that nobody chose → a face chosen for the character
- Weight 800–900 headlines by reflex → size and colour for hierarchy; heavy only if the world is heavy
- One italic, coloured or highlighted word in the headline → a plain headline; let the composition carry the emphasis
- ALL-CAPS tracked labels above everything → sentence case, or remove the label
- Mono for small labels as a "tech" costume → the text face
- Too many sizes and weights → a short scale and two or three weights
- Negative tracking on small text → 0 below 16px
- Orphaned single words on headings → `text-wrap: balance`

## Icons and imagery
- Emoji as icons or bullets → one line-icon family, or no icon
- The same icon tile on every card → a distinct, meaningful icon per item, or none
- ✨ for anything AI → remove
- Stock robots, glowing brains, circuits, holograms, rockets, 3D blobs → show what the product produces
- Generic stock (handshakes, laptops on desks, diverse team laughing) → the specific physical subject, or the real product UI built in code
- Text or fake UI baked into an image → real HTML text
- A decorative visual on every section → visuals where they prove something

## Components
- A pill badge above the hero → remove, or a quiet text link if the news is real
- Three or more hero buttons, or avatar dots and stars under them → one primary and one secondary at most
- "Most popular" glowing on the middle plan → a quiet marker, only if true
- `PRO`, `New ✨` and `Beta 🚀` badges → remove, or quiet text
- Every corner the same radius, or everything a pill → radius by size; nested radii concentric
- The same soft `rgba(0,0,0,.1)` shadow under everything → depth only where it shows elevation
- Sparklines and progress rings standing in for content → real numbers with their comparison
- Rainbow or glowing chart bars → neutral series plus one highlight
- A gradient-tile logo with a sparkle → the wordmark in the main face, plus a simple flat mark
- `→` after every link and button label → only where it signals movement to another place

## Motion
- Fade-and-slide-up on every section as it scrolls in → one orchestrated entrance, then content stays put
- `animate-pulse` or `animate-ping`, pulsing green "live" dots → static, with a text label if the status is real
- Floating, bobbing or breathing elements → static
- `hover:scale-105` and lift on every card → colour or surface step; press scale 0.97
- `transition: all` → name the properties
- Bouncy springs everywhere → one ease-out curve; bounce only where the world is playful
- Parallax on text, scroll-jacking → normal scroll

## Copy
See `copy.md`. The short version: no hype words, no stock lines, no invented stats or testimonials, no greeting headlines, no exclamation marks, and no "X. Y." two-fragment headings on repeat.
