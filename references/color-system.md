# Colour system: ratios, strategies and harmonies

Read this when choosing how much of the page each colour gets, when the user picks a ratio in the questionnaire ("60/30/10", "mostly white with one bold colour"), or when checking a rendered page's balance. The palette itself comes from the product's world (direction card) or from `palettes.md`; this file decides proportion and relationship.

## 1. What a ratio measures

A colour ratio is the **share of visible screen area** each colour role covers, measured across a full-page screenshot, not per component.

- **Dominant**: the page ground plus large surfaces (section backgrounds, big panels).
- **Secondary**: the second ground: alternating section bands, large cards or panels, the footer, image-tinted areas, large illustration fields.
- **Accent**: calls to action, links, key numbers, focus rings, selected states, one illustration detail.
- Body text ink is **not** counted. It belongs to the ground it sits on. Photographs count as their dominant colour; a page that is mostly photography is judged on its non-photo areas.

When the user picks a ratio, it overrides the strategy defaults in `craft-floor.md`. The rest of the craft rules still apply: contrast, colour as roles, quiet chrome, and the avoid list (no gradients, no cream grounds, violet flagged).

## 2. Ratio options

| Option | Split (dominant / secondary / accent) | Strategy it belongs to | Feel | Good for |
|---|---|---|---|---|
| **Classic balance** | 60 / 30 / 10 | Full palette, lite | balanced, confident | most marketing sites, restaurants, services |
| **Restrained** | 70 / 20 / 10 | Restrained | calm, clear | SaaS, professional services, apps with marketing pages |
| **Quiet** | 80 / 15 / 5 | Restrained | spare, focused | dashboards, docs, luxury, galleries (the work brings the colour) |
| **Duo split** | 50 / 40 / 10 | Committed | rhythmic, editorial | pages that alternate two strong grounds section by section |
| **Two accents** | 60 / 20 / 10 / 10 | Full palette | lively but ordered | products that need a second signal (data series, a highlight) |
| **Committed** | one saturated colour owns 30–60% | Committed | brand-forward, bold | launches, consumer brands, campaigns |
| **Drenched** | 90 / 10 | Drenched | immersive, poster-like | single-product pages, events, portfolios, a single hero section |
| **Monochrome** | one hue in 5–7 lightness steps, plus neutral text | Restrained or drenched | unified, crafted | brands built on one colour, calm tools, editorial |

Rules for each:

- **60 / 30 / 10.** 60 is the page ground and most section grounds. 30 is one or two section bands, the footer and large cards or image fields. 10 is buttons, links, key numbers and one detail in an illustration. The 10 is concentrated, not sprinkled: if every heading, icon and border takes the accent, it is no longer 10.
- **70 / 20 / 10 and 80 / 15 / 5.** The secondary is usually a tinted neutral (a surface step of the ground's hue), not a second hue. The accent appears in the action and in one bright moment.
- **50 / 40 / 10.** Two grounds of similar weight alternate (for example light stone and deep forest). Each section commits to one ground; never split a section half and half. The accent must pass 3:1 on *both* grounds.
- **60 / 20 / 10 / 10.** Accent A is the only action colour (buttons, links, focus). Accent B is for highlights, data or illustration and never appears on a button. Two action colours confuse people about what is clickable.
- **Committed.** The saturated colour is a ground, not a stroke: whole sections or the hero are that colour. Text on it uses its on-colour (`palette.py roles` gives the best one).
- **Drenched.** The surface is the colour, the text is a deep or pale version of the same hue, and one accent is the only other colour. Good for one section or a short page; on long pages give the eye a neutral break.
- **Monochrome.** Build the ramp in OKLCH: fix hue and chroma, step lightness (for example 0.97, 0.90, 0.75, 0.55, 0.40, 0.25). Text uses the deepest step or a near-black tinted with the hue. Add a contrasting accent only for the action, or keep the action in the deepest step.

Dark mode keeps the same split: the dominant becomes the dark ground and surface steps get lighter as they rise. Never invert a light palette mechanically.

## 3. Choosing a ratio

- **From the surface mode:** Operate (apps, dashboards) defaults to 80/15/5 or 70/20/10. Read (docs, articles) defaults to 80/15/5. Persuade (landing, marketing) and Experience (portfolio, showcase) may use any option and should be bolder when the brief allows.
- **From the direction card:** the card's Palette line names the strategy *and* the ratio, for example `Palette: committed, 50/40/10, forest #1c352d / stone #e9ecea / tomato #db1a1a / ink #0f1a14`.
- **From the questionnaire:** the user's answer pins it (level 1 in the order of authority).

## 4. Harmony: how the hues relate

Harmony decides which hues the palette uses; the ratio decides how much of each. Generate with `scripts/palette.py`:

```
python scripts/palette.py harmony "#2c3930" --scheme complementary
```
Output lists each colour with its OKLCH value. The script turns the hue in OKLCH and keeps lightness and chroma, so the results are perceptually matched; adjust lightness afterwards for roles (grounds light or dark, accents mid).

| Scheme | Hues | Use with | Watch for |
|---|---|---|---|
| `mono` | one hue, lightness steps | Monochrome, Quiet, Drenched | needs an accent or strong type to avoid flatness |
| `analogous` | neighbours (±30°) | Restrained, Classic balance | low contrast between hues; separate by lightness |
| `complementary` | opposite (180°) | any ratio, with the complement as the 10% accent only | 50/50 complements vibrate; never use both at full chroma in equal area |
| `split` | base + 150° + 210° | Two accents, Classic balance | the two split hues become accent A and B |
| `triadic` | 120° apart | Two accents, playful styles (Memphis, dopamine, Bauhaus) | lower the chroma of two of the three |
| `tetradic` | four hues, 90° apart | maximalism only | hard to balance; give one hue the dominant role |

Harmony must still respect the flags: a turn that lands in the violet range (hue 280–330) is flagged; pick the neighbouring result or lower its chroma below 0.045.

## 5. Checking contrast while you choose

```
python scripts/palette.py roles bg="#e9ecea" text="#0f1a14" accent="#db1a1a" secondary="#1c352d"
python scripts/palette.py check "#e9ecea" "#1c352d" "#db1a1a"
python scripts/palette.py ink "#1c352d" --target 7
```
- `roles` reports each role on the ground and the best label colour for text on the accent.
- `check` prints every pair. Its `FLAGS: cream` note matters only for colours used as **grounds**: warm off-white as text on a dark ground is fine.
- `ink` derives a text colour of the same hue that reaches the target contrast on a ground.

## 6. Measuring the rendered page

After building, take a **full-page** Playwright screenshot (`browser_take_screenshot` with `fullPage: true`) and measure it:

```
python scripts/palette.py ratio page.png --target 60,30,10 --top 6
```
- The script groups pixels into colour families, lists the largest, and compares the largest families with the target **in order**: the biggest family against the first number, the second against the second, and so on.
- A family passes when it is within 8 percentage points or 25% of the target, whichever is larger. Text, photographs and anti-aliasing add small families; judge the top shares, not exact numbers.
- For 60/20/10/10 pass four numbers; for drenched pass `90,10`. Monochrome and committed ratios are checked by eye on the list: one hue's families should add up to the intended share.
- If the measure is off, move area, not hue: turn a section band to the secondary ground, or take the accent off borders and icons and keep it on actions.

## 7. Worked example

A cycling repair shop with a dark earthy palette from `palettes.md` (Earth group, `2c3930 / 3f4f44 / a27b5c / dcd7c9`), using 60/30/10 in dark mode:

- 60: `#2c3930` page ground and most sections.
- 30: `#3f4f44` for the booking band, the footer and the price table panels.
- 10: `#a27b5c` for the "Book a repair" buttons, links and the one highlighted price; label colour on it `#000000` (5.52:1).
- Text: `#dcd7c9` on the ground (8.41:1). It is a warm off-white used as text, which is fine; it would be flagged as a cream ground.
- Check: `palette.py ratio shop.png --target 60,30,10` should report roughly 60 / 30 / 10 for the three greens and browns, with small families for photos and text.
