# Fixing an existing AI-looking screen (the unslop workflow)

Use this when the user hands over something that already exists, such as a Bolt, Lovable or v0 build, a vibecoded screen, a live URL or a screenshot, and says it looks generic, AI-made or basic. Adapted from unslop by Damir Sokolovsky (CC BY 4.0).

Unslopping fixes the craft and keeps the product. Features, content and section order stay; what changes is that every size, colour, word and image becomes deliberate. Removing slop is only half the job: a screen that is clean but could belong to anyone is just the next template. Finish with a screen only this product could have.

## 1. Get the screen in front of you

- **Code available**: find the files that render it, run it, and screenshot it with Playwright. Judge what people see, not only the code.
- **Only a live link**: fetch the page and rebuild it as one static HTML file that matches closely. Treat that as the original.
- **Only a screenshot**: rebuild the screen as static HTML first, matching closely.
- For the last two, the result is a redesigned page in code that the user can hand to whoever owns the real site. Say so in the report.

## 2. Audit

Go through `user-avoid-list.md` first, then `anti-slop.md`. List every tell you find, one line each, with where it lives (file:line or the screen region). If the screen is in Urdu, Arabic, Persian or Hebrew, read `rtl.md` first; its rules win where they differ.

## 3. Decide how much to change

Read the audit honestly before planning:

- **Heavy slop**: many tells across colour, type, icons and copy. Run the full process: a direction card (SKILL.md step 2), then all the passes below.
- **Light slop**: mostly designed, with a few tells left. Use **polish mode**: fix only what the audit found, take the direction from the existing brand, and keep the palette, type, layout and visual. Put bigger ideas in the report as suggestions, not changes.
- **No slop**: say so plainly. Suggest two or three refinements at most, with exact values, and apply them only if the user agrees. Never change a good screen just to make it different.

If the product has a real brand (a logo file, a colour, a typeface that isn't slop), keep it and build around it. A violet-to-blue gradient, sparkles and glow are slop even inside the logo, unless the user says they are the brand.

## 4. Show the audit and the direction, then wait

Changing direction later means redoing everything. Ask through the question tool if one exists. Skip the wait only if the user already said "just do it".

## 5. Fix in passes, in this order

Finish each pass across the whole screen before starting the next. When nearly every line changes, plan all the passes, then write the new screen in one go with every pass applied.

1. **Spacing.** Everything else reads differently once the rhythm is right. Values are in `craft-floor.md`.
2. **Colour.** One tinted neutral ramp, roles, one accent. For apps and dashboards, see `apps-dashboards.md`.
3. **Icons.** Emoji become line icons from one set, at one size and stroke, in the text-role colour. Drop icons that add nothing.
4. **Copy.** Before type and layout, because headline length decides size and placement. See `copy.md`.
5. **Type.**
6. **Layout.** Keep the sections and their order; inside a section, alignment and proportions may change.
7. **Details.** Radius, borders, depth, states, charts.
8. **Visuals.** See `visuals.md`.
9. **Motion.** See `motion.md`.

Do not:
- rename the product, or change what it is
- invent features, claims or data
- replace removed decoration with new decoration, or swap one trend for another (glass, grain, neon, bento), unless the user picked that style
- treat this as a redesign: if the user asked for a redesign of their site rather than a fix, follow `redesign.md` and its change budget instead
- fall back to the same look for every product

## 6. Check

Run the SKILL.md checklist, render again at 1440 and 390, and compare against the audit list. Anything still on the list gets fixed. Use at most three render rounds.

## 7. Report

The direction, a few lines per pass on what changed, any image prompt you wrote, every stand-in asset, and every "Need content for it" slot.
