# Apps and dashboards (Operate surfaces)

On screens people work in, ambition shows as precision and restraint. The moments come from the product itself: a chart drawn with care, figures set beautifully, real content, a status that reads at a glance. Dashboards almost never need generated images. Partly adapted from unslop (CC BY 4.0).

## Shell

- The app fills the viewport: sidebar 240–280, fluid content capped around 1440–1600, page padding 24–32. Never shrink an app into a narrow centred column.
- Top bar or page header 56–64 tall.
- Navigation is the densest part: rows 32–36 tall, 2–4 between them. A section label sits closer to its own items than to the section above it (about 24 above, 8 below). Measure the sidebar after building, because it is where spacing breaks most often.
- The title names the context (the page name or the period), never a greeting like "Welcome back, Hasan!".

## Colour

- Backgrounds, surfaces, borders and text stay neutral. A screen whose background reads as orange, blue or green has gone too far. The world shows in the accent, the charts and the moments.
- Three text roles: primary, secondary and muted. One accent, used rarely: the primary action, the selection, or the one number that matters.
- Semantic colours (success, warning, error) carry meaning only and are toned down to sit inside the palette.
- Dark themes: depth from surface steps and hairlines, not shadows. The primary button can be an off-white from the ramp with dark text.

### Starting neutral ramps

Tint very slightly toward the world; keep saturation low.

| Role | Dark graphite | Dark warm | Dark ink | Light graphite | Light ink |
|---|---|---|---|---|---|
| Deepest (sidebar) | #0f0f10 | #12110f | #07080d | | |
| Page | #141415 | #161513 | #0b0d14 | #fafafa | #f5f7fa |
| Card | #19191b | #1c1a18 | #11141c | #ffffff | #ffffff |
| Raised (active row, input) | #232325 | #262421 | #1a1e28 | #f4f4f5 | #eceff4 |
| Primary text | #ededed | #efe9de | #eef0f5 | #171717 | #111827 |
| Secondary text | #a1a1a6 | #aaa398 | #a3a9b8 | #525252 | #4b5565 |
| Muted text and icons | #85858b | #8a847a | #7a8296 | #737373 | #6b7487 |

Hairlines are primary text at 8%. Muted text is for meta only and stays near 4.5:1. (Light warm ramps are left out on purpose: they drift into the cream the user bans.)

## Data and charts

- **Stat cards** show a label, a big figure (tabular, weight 500) and a change with its comparison ("+12% vs last month"). No sparklines, mini bars or decorative icons in them.
- **One main chart** is clearly the biggest thing on the screen, at least two thirds of the content width and 280–360 tall. Other data is smaller and different in kind: a ranked list with thin bars, or a short table.
- **Pick the chart for the data**: trend is a line, comparison is bars, share is one stacked bar or a list with bars, a goal is a progress bar.
- **Colour in charts**: one accent on the thing that matters, everything else in neutral steps. Use several hues only to tell series apart, with one leading. No rainbow bars, no glowing bars, no uppercase day labels.
- Muted grid and muted axis labels. Replace placeholder noise with data that tells something.
- **Vary the sizes.** Equal cards side by side read as a template; give the grid a rhythm.
- For deeper chart work, also load the `dataviz` skill.

## Tables and lists

- Header, row in use, selected row and keyboard focus must each read differently.
- Numbers align right in one column with `tabular-nums` and one format across the screen.
- Counts and meta are plain muted text, not glowing pills. Keyboard shortcuts are small keycaps.
- The active nav or row state is a small surface step with a hairline highlight, not a gradient.
