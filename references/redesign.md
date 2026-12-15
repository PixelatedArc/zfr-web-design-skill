# Redesigning a site the user shares

Read this whenever the user shares an existing website (a URL, screenshots, a Webflow or Bolt project) and asks to **redesign** it. This is the user's standing rule:

> Don't create a design that is the complete opposite of the shared site. Change it by about **70–80%**. If the user names a different percentage, use theirs.

## Which path is this?

| The user says | Path | How much changes |
|---|---|---|
| "Redesign this", "make this look better", "new look for this site" | **This file** | the change budget: 70–80% by default, or the user's number |
| "Fix this", "unslop this", "this looks AI-made", "polish it" | `fix-existing.md` | decided by the slop audit (heavy, light or none) |
| "Add a page", "build the next section", "match the site" | Extend: copy the Home page's patterns (user's Webflow rule) | about 0%: inherit everything |

If a request is both ("this Bolt site looks AI-made, redesign it"), run the `fix-existing.md` audit to find the tells, then use the change budget from this file to plan the redesign. When the path is unclear, ask in one line.

## The change budget

Score the redesign over ten visual dimensions. Each one is **changed** (1), **partly changed** (0.5) or **kept** (0). A dimension counts as changed only when a visitor would notice the difference at a glance; a tweak is "partly".

| # | Dimension | Changed means |
|---|---|---|
| 1 | Layout and grid | different column structure, alignment system or widths |
| 2 | Section rhythm | different section shapes, density and pacing (content and its order may stay) |
| 3 | First viewport | a different hero composition and proof |
| 4 | Type families | a different display or text face |
| 5 | Type treatment | a different scale, weight, case or spacing system |
| 6 | Colour system | different palette, ratio or strategy |
| 7 | Imagery treatment | different photo direction, crops, illustration or 3D approach |
| 8 | Component shape | different radius, borders, depth and button style |
| 9 | Icons and graphic details | a different icon family, signature detail or pattern |
| 10 | Motion and interaction | different hover, transitions and interactive moments |

**Change % = (sum of scores) × 10.** The default target of 70–80% means changing 7–8 of the ten and keeping 2–3 that the current site does well. If the user says a number ("only 40%", "go 90%"), aim for that number of points instead.

## What stays, whatever the percentage

These are **identity anchors**, not scored dimensions. Keep them unless the user says otherwise:

- the logo, the business name and the brand's core hue (lightness and chroma may move; the hue family stays)
- the content and its facts: copy, prices, services, contact details (missing copy follows the "Need content for it" rule)
- the navigation labels and page structure (information architecture)
- the **character**: same tone register, same price feel, same audience. Don't flip light to dark, serious to playful or luxury to budget unless the user asks or the use scene clearly demands it. This is what "not the complete opposite" means.

Pick the 2–3 kept dimensions from what the current site does best: often its photography, its type family or its colour ratio. Keeping strengths is what makes the new site feel like an evolution the owner recognises.

## The avoid list wins

Anything on `user-avoid-list.md` that the current site has (a cream ground, Instrument Serif, arrows on every button, pulsing dots...) is changed **even if that dimension was meant to be kept**. Count it as changed, and say so in the report: "kept the type treatment except the italic headline word, which is on your avoid list."

## Process

1. **Capture the original.** Screenshot it at 1440 and 390 with Playwright (or use the user's screenshots). List what it does well and what it does badly.
2. **Choose the kept dimensions** (2–3 by default) and write them into the direction card as a line: `Change budget: 75% (keeps type families and photography)`.
3. **Run the normal process** (SKILL.md steps 1–7). The direction must still come from the product's world; the budget limits how far it travels from the original, not how well it is crafted.
4. **Score before reporting.** Put the original and the new design side by side and fill the table honestly. If the score is outside the target by more than 10 points, adjust: bring back a strength, or push a dimension that barely moved.

## Report format

Add this table to the hand-off report:

| Dimension | Original | New | Score |
|---|---|---|---|
| Layout and grid | centred single column | 12-column asymmetric | 1 |
| ... | ... | ... | ... |
| **Total** | | | **7.5 / 10 = 75%** |

Follow it with one line on the anchors kept and any avoid-list items changed on top of the budget.
