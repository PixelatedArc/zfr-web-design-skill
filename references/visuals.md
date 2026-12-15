# Visuals

Read this before choosing or making the hero visual or any bright moment. Partly adapted from unslop (CC BY 4.0).

## Decide what the visual is

1. **Does the screen need one?** Dashboards, settings and most app screens don't. Landing heroes and empty states usually do.
2. **Write it as one sentence** from the world and the character before searching or generating. If you can't, the idea isn't clear yet. (Shape examples only, never reuse them: backups → a small lighthouse on a dark rocky coast, its beam into fog; meditation → a cup of tea steaming on a windowsill at first light.)
3. **Show the product** when there's no photograph to carry the hero: a preview built in code of the one moment that proves the headline, not the whole app. A scheduling tool shows one week with a booked slot; a code-review tool, one diff with a comment. Use plausible data, labelled as placeholder.
4. **Photographs** come from the Unsplash connector or the sources in `stock-images.md` (Pixabay, Pexels, Openverse, Commons, The Met, Art Institute of Chicago), searched by the physical subject. One decisive photo beats five average ones.

Avoid unless the product is literally about them: glossy blobs, orbs, nebulas, liquid chrome, floating cubes, neon circuits, holograms, glowing brains, robots, rockets, crystals.

## Styles that work (pick one and keep it for the page)

- **Painted background art**: a calm sky or landscape with one subject. Warm, human products.
- **Cinematic photo of one object** in simple dramatic light on a plain field. Calm, serious, trustworthy products.
- **Soft stylised 3D**: one small scene with matte materials and gentle light. Playful or friendly products.
- **Product object render**: a real-looking card, phone or package, studio-lit, as a moment inside the UI.
- **Light and optics**: one physical phenomenon on a dark field. Technical or data products.
- **Engraving or print** in one ink, only when the whole page lives in that print world.
- **The product's own material**: the world's objects drawn in code, like the tool-board silhouettes in the skill test.

What fails: several subjects or a collage; a print style on one image while the rest is plain modern UI; asking image models for grain or paper texture (they bake a checker pattern); purple and blue glossy abstractions.

## Objects for moments

- One object, studio-lit, on a plain background in the exact page colour, with a soft contact shadow and nothing else in frame.
- Ask for the angle the layout needs. Cut it out if the tool can; otherwise mask it into the page colour.
- Place it overlapping a card or window edge, slightly rotated, with a soft shadow in the ramp's darkest colour.
- Everything inside one visual tells the same story (the same client, number and amount across the list and the device).

## Generating images

Load the `image-generation` skill. Show the user the prompt, model and size and ask before running. Run once, judge it against the sentence and the palette, and change the prompt rather than rerolling.

Prompt recipe, in order: subject (the one sentence) → setting → light and palette (name the page background colour so edges blend, and the light direction) → one style → composition (where the subject sits so text has room; for a full hero ask for 16:9 or wider) → exclusions (no text, letters, logos, UI or watermark) → format (the slot's aspect ratio at twice display size).

With no image tool, build what you can in code, leave an empty slot of the right size (a plain surface step, no text inside), and put the prompt in the report rather than on the page.

## Putting it on the page

- WebP or AVIF at 2x, with a real `alt`, fixed dimensions, and high priority for the hero.
- Match image edges to the page background, or fade with a mask such as `mask-image: radial-gradient(closest-side, #000 70%, transparent)`.
- Static, or one slow subtle motion. No parallax.
- No captions explaining the image. Put credits in one footer line.

## Code treatments (optional, main visual only)

- **Glyphs**: draw the image as a grid of characters chosen by brightness, ideally from the product's own material (finance `. : 1 7 4 0 $ %`, code `{ } < > = #`). Sample the image once onto a small canvas, pre-render a glyph atlas, animate at most 8–12 steps a second, and pause off screen.
- **Duotone**: map brightness onto the darkest surface and the accent. CSS uses a greyscale image under a `mix-blend-mode: color` layer; SVG uses `feColorMatrix`.
- **Not used**: dithering and halftone dot treatments. The user bans dithering, and halftone reads the same way.
