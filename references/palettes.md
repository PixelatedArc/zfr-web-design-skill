# Palette library

Read this when picking colours from a library rather than deriving them from the product world, or when the questionnaire answer is "show me palettes". The full set (1,455 palettes) lives in `assets/palettes.json`; this page lists the 60 curated Color Hunt picks and the 17 Happy Hues palettes. Every number below was computed by `scripts/palette.py` (WCAG 2.x contrast), not copied from the source sites.

## Contents
1. How to use a library palette
2. Rules the library already applies
3. Curated Color Hunt palettes (10 moods x 6)
4. Happy Hues palettes (with fixed roles)
5. Searching the full library
6. Sources

## 1. How to use a library palette

- A library palette is a starting point, not the brand. Run the direction card first; pick a palette that fits the World line, then adjust hue or lightness in OKLCH so it belongs to this product.
- Assign roles before using it: **bg** (the ground, the largest area), **text**, **accent** (CTA and key marks), **secondary** (surfaces, borders, a second ground or supporting tone). Then pick a ratio from `color-system.md`; the ratio decides how much area each role gets.
- `on-accent` is the label colour for text placed on the accent (buttons, tags). Use it; do not guess white.
- Re-run `python scripts/palette.py roles bg=... text=... accent=...` after any change. Body text must stay at 4.5:1 or more, large text and UI parts at 3:1 or more.
- "text derived" means the source palette had no colour dark (or light) enough for body text, so a same-hue ink was derived at 7:1 with `palette.py ink`. Keep it or replace it with another ink that passes.
- Never present a library palette to the client as "from Color Hunt". It is reference material; the final palette is yours.

## 2. Rules the library already applies

- **Cream grounds are excluded** (user avoid list): any warm off-white or beige ground (OKLCH hue 40 to 115, lightness 0.82 and up, chroma 0.004 to 0.12; or lightness 0.92 and up with chroma up to 0.16) is flagged `cream`. Pure white, `#fffffe` and cool greys are not cream. Warm off-white used as *text* on a dark ground is allowed; it is not a ground.
- **Violet is flagged** (the default AI accent): hue 280 to 330 with chroma 0.045 or more, in any role. Use a flagged palette only when the brand really is violet and the user has said so.
- **plain-grey** marks mid greys with almost no chroma (lightness 0.30 to 0.88, chroma under 0.012). It is advisory: fine as a border or raised surface, dull as a main ground.
- Counts in the full library: 1455 palettes, 693 with a cream ground, 240 with violet in a role. Curated picks below have none of these, pass text 4.5:1, accent 3:1 on bg and label 4.5:1 on the accent, and no two picks in a mood share both accent hue (within 25 degrees) and a similar ground.

## 3. Curated Color Hunt palettes

Columns: **bg** ground, **text** body text, **accent** CTA colour with its contrast on bg, **on-accent** label colour on the accent, **secondary** support colour. Contrast is shown as ratio:1. Link opens the original palette.

### Dark (dark grounds, low-key accents)

| id | mode | bg | text (contrast) | accent (on bg) | on-accent (contrast) | secondary | note |
|---|---|---|---|---|---|---|---|
| [040d12183d3d5c837493b1a6](https://colorhunt.co/palette/040d12183d3d5c837493b1a6) | dark | `#040d12` | `#93b1a6` (8.47) | `#5c8374` (4.62) | `#000000` (4.95) | `#183d3d` |  |
| [22283131363f76abaeeeeeee](https://colorhunt.co/palette/22283131363f76abaeeeeeee) | dark | `#222831` | `#eeeeee` (12.78) | `#76abae` (5.79) | `#000000` (8.2) | `#31363f` |  |
| [ff204ea0153e5d0e4100224d](https://colorhunt.co/palette/ff204ea0153e5d0e4100224d) | dark | `#00224d` | `#95b0d4` (7.06) | `#ff204e` (4.16) | `#000000` (5.56) | `#a0153e` | text derived |
| [0b244719376d576cbca5d7e8](https://colorhunt.co/palette/0b244719376d576cbca5d7e8) | dark | `#0b2447` | `#a5d7e8` (9.93) | `#576cbc` (3.15) | `#ffffff` (4.91) | `#19376d` |  |
| [222831393e46948979dfd0b8](https://colorhunt.co/palette/222831393e46948979dfd0b8) | dark | `#222831` | `#dfd0b8` (9.78) | `#948979` (4.31) | `#000000` (6.11) | `#393e46` |  |
| [0926351b42425c83749ec8b9](https://colorhunt.co/palette/0926351b42425c83749ec8b9) | dark | `#092635` | `#9ec8b9` (8.51) | `#5c8374` (3.69) | `#000000` (4.95) | `#1b4242` |  |

### Neon (saturated, electric accents; use with restraint)

| id | mode | bg | text (contrast) | accent (on bg) | on-accent (contrast) | secondary | note |
|---|---|---|---|---|---|---|---|
| [060047b3005ee90064ff5f9e](https://colorhunt.co/palette/060047b3005ee90064ff5f9e) | dark | `#060047` | `#ff5f9e` (6.71) | `#e90064` (4.23) | `#000000` (4.64) | `#b3005e` |  |
| [b6fffa98e4ff80b3ff687eff](https://colorhunt.co/palette/b6fffa98e4ff80b3ff687eff) | light | `#b6fffa` | `#1e5956` (7.13) | `#687eff` (3.1) | `#000000` (6.01) | `#80b3ff` | text derived |
| [f6f1e9ffd93dff84004f200d](https://colorhunt.co/palette/f6f1e9ffd93dff84004f200d) | dark | `#4f200d` | `#f6f1e9` (12.08) | `#ff8400` (5.53) | `#000000` (8.55) | `#ffd93d` |  |
| [000957344cb7577bc1ffeb00](https://colorhunt.co/palette/000957344cb7577bc1ffeb00) | light | `#ffeb00` | `#000957` (14.56) | `#344cb7` (5.98) | `#ffffff` (7.33) | `#577bc1` |  |
| [1d2b537e2553ff004dfaef5d](https://colorhunt.co/palette/1d2b537e2553ff004dfaef5d) | light | `#faef5d` | `#1d2b53` (11.53) | `#ff004d` (3.27) | `#000000` (5.35) | `#7e2553` |  |
| [000000f72798f57d1febf400](https://colorhunt.co/palette/000000f72798f57d1febf400) | light | `#ebf400` | `#000000` (17.47) | `#f72798` (3.06) | `#000000` (5.69) | `#f57d1f` |  |

### Retro (warm browns, brick and faded tones)

| id | mode | bg | text (contrast) | accent (on bg) | on-accent (contrast) | secondary | note |
|---|---|---|---|---|---|---|---|
| [fff8f0c085528c5a3c4b2e2b](https://colorhunt.co/palette/fff8f0c085528c5a3c4b2e2b) | dark | `#4b2e2b` | `#fff8f0` (11.55) | `#c08552` (3.89) | `#000000` (6.71) | `#8c5a3c` |  |
| [5e00069b0f06d53e0feed9b9](https://colorhunt.co/palette/5e00069b0f06d53e0feed9b9) | dark | `#5e0006` | `#eed9b9` (10.32) | `#d53e0f` (3.06) | `#ffffff` (4.64) | `#9b0f06` |  |
| [f3f4f4853953612d532c2c2c](https://colorhunt.co/palette/f3f4f4853953612d532c2c2c) | light | `#f3f4f4` | `#2c2c2c` (12.67) | `#853953` (7.03) | `#ffffff` (7.75) | `#612d53` |  |
| [093fb4fffcfbffd8d8ed3500](https://colorhunt.co/palette/093fb4fffcfbffd8d8ed3500) | light | `#fffcfb` | `#093fb4` (8.63) | `#ed3500` (4.02) | `#000000` (5.11) | `#ffd8d8` |  |
| [2029404b40389a8678caaa98](https://colorhunt.co/palette/2029404b40389a8678caaa98) | dark | `#202940` | `#caaa98` (6.68) | `#9a8678` (4.16) | `#000000` (6.05) | `#4b4038` |  |
| [e9e3dfff7a30465c88000000](https://colorhunt.co/palette/e9e3dfff7a30465c88000000) | dark | `#000000` | `#e9e3df` (16.51) | `#ff7a30` (8.07) | `#000000` (8.07) | `#465c88` |  |

### Earth (forest, clay, olive, stone)

| id | mode | bg | text (contrast) | accent (on bg) | on-accent (contrast) | secondary | note |
|---|---|---|---|---|---|---|---|
| [2c39303f4f44a27b5cdcd7c9](https://colorhunt.co/palette/2c39303f4f44a27b5cdcd7c9) | dark | `#2c3930` | `#dcd7c9` (8.41) | `#a27b5c` (3.18) | `#000000` (5.52) | `#3f4f44` |  |
| [0a400c819067b1ab86fefae0](https://colorhunt.co/palette/0a400c819067b1ab86fefae0) | dark | `#0a400c` | `#fefae0` (11.39) | `#819067` (3.49) | `#000000` (6.11) | `#b1ab86` |  |
| [e7efc7aec8a48a784e3b3b1a](https://colorhunt.co/palette/e7efc7aec8a48a784e3b3b1a) | light | `#e7efc7` | `#3b3b1a` (9.61) | `#8a784e` (3.6) | `#000000` (4.87) | `#aec8a4` |  |
| [313647435663a3b087fff8d4](https://colorhunt.co/palette/313647435663a3b087fff8d4) | dark | `#313647` | `#fff8d4` (11.22) | `#a3b087` (5.21) | `#000000` (9.11) | `#435663` |  |
| [1c352da6b28bf5c9b0f9f6f3](https://colorhunt.co/palette/1c352da6b28bf5c9b0f9f6f3) | dark | `#1c352d` | `#f9f6f3` (12.21) | `#f5c9b0` (8.68) | `#000000` (13.86) | `#a6b28b` |  |
| [9cb0806187642b5748273338](https://colorhunt.co/palette/9cb0806187642b5748273338) | dark | `#273338` | `#9cb080` (5.52) | `#618764` (3.18) | `#000000` (5.15) | `#2b5748` |  |

### Cool (blues, teals, mints)

| id | mode | bg | text (contrast) | accent (on bg) | on-accent (contrast) | secondary | note |
|---|---|---|---|---|---|---|---|
| [d6efd880af81508d4e1a5319](https://colorhunt.co/palette/d6efd880af81508d4e1a5319) | light | `#d6efd8` | `#1a5319` (7.49) | `#508d4e` (3.26) | `#000000` (5.26) | `#80af81` |  |
| [3674b5578fcaa1e3f9d1f8ef](https://colorhunt.co/palette/3674b5578fcaa1e3f9d1f8ef) | light | `#d1f8ef` | `#34564f` (7.09) | `#3674b5` (4.25) | `#ffffff` (4.85) | `#578fca` | text derived |
| [181c143c3d37697565ecdfcc](https://colorhunt.co/palette/181c143c3d37697565ecdfcc) | dark | `#181c14` | `#ecdfcc` (13.16) | `#697565` (3.56) | `#ffffff` (4.84) | `#3c3d37` |  |
| [fff2f2a9b5df7886c72d336b](https://colorhunt.co/palette/fff2f2a9b5df7886c72d336b) | light | `#fff2f2` | `#2d336b` (10.7) | `#7886c7` (3.18) | `#000000` (6.03) | `#a9b5df` |  |
| [0f28541c4d8d4988c4bde8f5](https://colorhunt.co/palette/0f28541c4d8d4988c4bde8f5) | light | `#bde8f5` | `#0f2854` (11.03) | `#1c4d8d` (6.42) | `#ffffff` (8.41) | `#4988c4` |  |
| [35374b34495550727b78a083](https://colorhunt.co/palette/35374b34495550727b78a083) | dark | `#35374b` | `#c5c9e2` (7.12) | `#78a083` (3.97) | `#000000` (7.15) | `#50727b` | text derived |

### Warm (ambers, oranges, wine)

| id | mode | bg | text (contrast) | accent (on bg) | on-accent (contrast) | secondary | note |
|---|---|---|---|---|---|---|---|
| [343131a04747d8a25eeedf7a](https://colorhunt.co/palette/343131a04747d8a25eeedf7a) | light | `#eedf7a` | `#343131` (9.49) | `#a04747` (4.43) | `#ffffff` (6.02) | `#d8a25e` |  |
| [5f0f40fb8b24e364149a031e](https://colorhunt.co/palette/5f0f40fb8b24e364149a031e) | dark | `#5f0f40` | `#fb8b24` (5.41) | `#e36414` (3.74) | `#000000` (6.09) | `#9a031e` |  |
| [f3f3e027548a183b4edda853](https://colorhunt.co/palette/f3f3e027548a183b4edda853) | dark | `#183b4e` | `#f3f3e0` (10.54) | `#dda853` (5.52) | `#000000` (9.8) | `#27548a` |  |
| [280905740a03c3110ce6501b](https://colorhunt.co/palette/280905740a03c3110ce6501b) | dark | `#280905` | `#e6501b` (4.88) | `#c3110c` (3.01) | `#ffffff` (6.16) | `#740a03` |  |
| [f3feb8ffde4dffb22cff4c4c](https://colorhunt.co/palette/f3feb8ffde4dffb22cff4c4c) | light | `#f3feb8` | `#525830` (7.03) | `#ff4c4c` (3.07) | `#000000` (6.39) | `#ffb22c` | text derived |
| [f4e7e1ff9b45d5451b521c0d](https://colorhunt.co/palette/f4e7e1ff9b45d5451b521c0d) | dark | `#521c0d` | `#f4e7e1` (11.34) | `#d5451b` (3.06) | `#000000` (4.69) | `#ff9b45` |  |

### Food (coffee, cocoa, spice; good for restaurants and products)

| id | mode | bg | text (contrast) | accent (on bg) | on-accent (contrast) | secondary | note |
|---|---|---|---|---|---|---|---|
| [2c36393f4e4fa27b5cdcd7c9](https://colorhunt.co/palette/2c36393f4e4fa27b5cdcd7c9) | dark | `#2c3639` | `#dcd7c9` (8.62) | `#a27b5c` (3.26) | `#000000` (5.52) | `#3f4e4f` |  |
| [1a120b3c2a21d5cea3e5e5cb](https://colorhunt.co/palette/1a120b3c2a21d5cea3e5e5cb) | dark | `#1a120b` | `#e5e5cb` (14.44) | `#d5cea3` (11.61) | `#000000` (13.18) | `#3c2a21` |  |
| [472d2d553939704f4fa77979](https://colorhunt.co/palette/472d2d553939704f4fa77979) | dark | `#472d2d` | `#dcbbba` (7.05) | `#a77979` (3.36) | `#000000` (5.65) | `#704f4f` | text derived |
| [3a3845f7ccacc69b7b826f66](https://colorhunt.co/palette/3a3845f7ccacc69b7b826f66) | dark | `#3a3845` | `#f7ccac` (7.74) | `#c69b7b` (4.57) | `#000000` (8.37) | `#826f66` |  |
| [3e3232503c3c7e6363a87c7c](https://colorhunt.co/palette/3e3232503c3c7e6363a87c7c) | dark | `#3e3232` | `#d1c1c1` (7.09) | `#a87c7c` (3.42) | `#000000` (5.83) | `#7e6363` | text derived |
| [000000262a56b8621be3ccae](https://colorhunt.co/palette/000000262a56b8621be3ccae) | dark | `#000000` | `#e3ccae` (13.51) | `#b8621b` (4.8) | `#000000` (4.8) | `#262a56` |  |

### Playful (bright, high-energy pairings)

| id | mode | bg | text (contrast) | accent (on bg) | on-accent (contrast) | secondary | note |
|---|---|---|---|---|---|---|---|
| [d6336cff4081ffb6c1fff5f8](https://colorhunt.co/palette/d6336cff4081ffb6c1fff5f8) | light | `#fff5f8` | `#5b5355` (6.99) | `#ff4081` (3.12) | `#000000` (6.3) | `#d6336c` | text derived |
| [03aed2f8de22f45b26d12052](https://colorhunt.co/palette/03aed2f8de22f45b26d12052) | light | `#f8de22` | `#4c461d` (7.02) | `#d12052` (3.82) | `#ffffff` (5.19) | `#f45b26` | text derived |
| [5b7e3ca2cb8be8f5bdc44545](https://colorhunt.co/palette/5b7e3ca2cb8be8f5bdc44545) | light | `#e8f5bd` | `#4b532c` (7.08) | `#c44545` (4.25) | `#ffffff` (4.9) | `#5b7e3c` | text derived |
| [d90000ffea938db355000000](https://colorhunt.co/palette/d90000ffea938db355000000) | dark | `#000000` | `#ffea93` (17.44) | `#d90000` (3.95) | `#ffffff` (5.31) | `#8db355` |  |
| [f5ebddf2765e315b8c413333](https://colorhunt.co/palette/f5ebddf2765e315b8c413333) | dark | `#413333` | `#f5ebdd` (10.19) | `#f2765e` (4.31) | `#000000` (7.52) | `#315b8c` |  |
| [1f06ac0f42c05882e8e3ef4f](https://colorhunt.co/palette/1f06ac0f42c05882e8e3ef4f) | light | `#e3ef4f` | `#1f06ac` (9.95) | `#0f42c0` (6.53) | `#ffffff` (8.2) | `#5882e8` |  |

### Wedding (Color Hunt wedding tag: romantic, formal, often deep wine, forest or navy grounds)

| id | mode | bg | text (contrast) | accent (on bg) | on-accent (contrast) | secondary | note |
|---|---|---|---|---|---|---|---|
| [f5eedc27548a183b4edda853](https://colorhunt.co/palette/f5eedc27548a183b4edda853) | dark | `#183b4e` | `#f5eedc` (10.22) | `#dda853` (5.52) | `#000000` (9.8) | `#27548a` |  |
| [30364facbac4e1d9bcf0f0db](https://colorhunt.co/palette/30364facbac4e1d9bcf0f0db) | dark | `#30364f` | `#f0f0db` (10.29) | `#e1d9bc` (8.4) | `#000000` (14.85) | `#acbac4` |  |
| [690b22e07a5ff1e3d31b4d3e](https://colorhunt.co/palette/690b22e07a5ff1e3d31b4d3e) | dark | `#690b22` | `#f1e3d3` (9.97) | `#e07a5f` (4.25) | `#000000` (7.11) | `#1b4d3e` |  |
| [f1f0e941644a0d4715e9762b](https://colorhunt.co/palette/f1f0e941644a0d4715e9762b) | dark | `#0d4715` | `#f1f0e9` (9.52) | `#e9762b` (3.67) | `#000000` (7.09) | `#41644a` |  |
| [0000005682b1739ec9ffe8db](https://colorhunt.co/palette/0000005682b1739ec9ffe8db) | dark | `#000000` | `#ffe8db` (17.81) | `#5682b1` (5.22) | `#000000` (5.22) | `#739ec9` |  |
| [db1a1afff6f68cc7c42c687b](https://colorhunt.co/palette/db1a1afff6f68cc7c42c687b) | light | `#fff6f6` | `#2c687b` (5.85) | `#db1a1a` (4.73) | `#ffffff` (5.03) | `#8cc7c4` |  |

### Popular (most-liked across Color Hunt, any mood)

| id | mode | bg | text (contrast) | accent (on bg) | on-accent (contrast) | secondary | note |
|---|---|---|---|---|---|---|---|
| [f9f7f7dbe2ef3f72af112d4e](https://colorhunt.co/palette/f9f7f7dbe2ef3f72af112d4e) | light | `#f9f7f7` | `#112d4e` (13.03) | `#3f72af` (4.64) | `#ffffff` (4.95) | `#dbe2ef` |  |
| [1b262c0f4c753282b8bbe1fa](https://colorhunt.co/palette/1b262c0f4c753282b8bbe1fa) | light | `#bbe1fa` | `#1b262c` (11.22) | `#3282b8` (3.04) | `#000000` (5.02) | `#0f4c75` |  |
| [2121213232320d737714ffec](https://colorhunt.co/palette/2121213232320d737714ffec) | light | `#14ffec` | `#212121` (12.68) | `#0d7377` (4.42) | `#ffffff` (5.62) | `#323232` |  |
| [2c3333395b64a5c9cae7f6f2](https://colorhunt.co/palette/2c3333395b64a5c9cae7f6f2) | light | `#e7f6f2` | `#2c3333` (11.58) | `#395b64` (6.6) | `#ffffff` (7.35) | `#a5c9ca` |  |
| [d14d72ffababfcc8d1fef2f4](https://colorhunt.co/palette/d14d72ffababfcc8d1fef2f4) | light | `#fef2f4` | `#5b5153` (6.99) | `#d14d72` (3.83) | `#000000` (5.01) | `#ffabab` | text derived |
| [faf3e0eabf9fb689731e212d](https://colorhunt.co/palette/faf3e0eabf9fb689731e212d) | dark | `#1e212d` | `#faf3e0` (14.46) | `#eabf9f` (9.5) | `#000000` (12.45) | `#b68973` |  |

## 4. Happy Hues palettes

Happy Hues gives each palette fixed roles across a full sample page. Columns: background, headline, paragraph (contrast), button fill / label (label contrast), section grounds used further down its sample page. A filled button only needs its label to contrast with the fill; a low fill-to-page ratio is fine as long as the button is still clearly a button (shape, size, position).

| # | mode | background | headline | paragraph | button / label | section grounds | status |
|---|---|---|---|---|---|---|---|
| [1](https://www.happyhues.co/palettes/1) | light | `#fffffe` | `#181818` | `#2e2e2e` (13.57) | `#4fc4cf` / `#181818` (8.56) | `#f6efef`, `#181818`, `#fbdd74` | secondary #994ff3 is violet: swap it |
| [2](https://www.happyhues.co/palettes/2) | light | `#fffffe` | `#00214d` | `#1b2d45` (13.91) | `#00ebc7` / `#00214d` (10.34) | `#f2f4f6`, `#001534`, `#ff5470` | ok |
| [3](https://www.happyhues.co/palettes/3) | light | `#fffffe` | `#094067` | `#5f6c7b` (5.35) | `#3da9fc` / `#fffffe` (2.53) -> label `#000000` | `#d8eefe`, `#ef4565` | ok |
| [4](https://www.happyhues.co/palettes/4) | dark | `#16161a` | `#fffffe` | `#94a1b2` (6.87) | `#7f5af0` / `#fffffe` (4.53) | `#242629`, `#fffffe` | excluded: violet; highlight #7f5af0 is violet: swap it |
| [5](https://www.happyhues.co/palettes/5) | light | `#f2f7f5` | `#00473e` | `#475d5b` (6.49) | `#faae2b` / `#00473e` (5.65) | `#00473e`, `#ffa8ba`, `#d8779a` | ok |
| [6](https://www.happyhues.co/palettes/6) | light | `#fffffe` | `#2b2c34` | `#2b2c34` (13.87) | `#6246ea` / `#fffffe` (5.85) | `#d1d1e9`, `#e45858` | excluded: violet; highlight #6246ea is violet: swap it |
| [7](https://www.happyhues.co/palettes/7) | light | `#fec7d7` | `#0e172c` | `#0e172c` (12.19) | `#0e172c` / `#fffffe` (17.82) | `#fffffe`, `#0e172c`, `#a786df` | excluded: violet; tertiary #a786df is violet: swap it |
| [8](https://www.happyhues.co/palettes/8) | light | `#f8f5f2` | `#232323` | `#222525` (14.22) | `#078080` / `#232323` (3.29) -> label `#ffffff` | `#fffffe`, `#feefe8`, `#078080` | excluded: cream ground |
| [9](https://www.happyhues.co/palettes/9) | light | `#eff0f3` | `#0d0d0d` | `#2a2a2a` (12.59) | `#ff8e3c` / `#0d0d0d` (8.5) | `#fffffe`, `#0d0d0d` | ok |
| [10](https://www.happyhues.co/palettes/10) | dark | `#004643` | `#fffffe` | `#abd1c6` (6.47) | `#f9bc60` / `#001e1d` (10.29) | `#abd1c6`, `#001e1d` | ok |
| [11](https://www.happyhues.co/palettes/11) | light | `#f9f4ef` | `#020826` | `#716040` (5.57) | `#8c7851` / `#fffffe` (4.26) -> label `#000000` | `#fffffe`, `#8c7851`, `#f25042` | excluded: cream ground |
| [12](https://www.happyhues.co/palettes/12) | dark | `#232946` | `#fffffe` | `#b8c1ec` (8.04) | `#eebbc3` / `#232946` (8.48) | `#d4d8f0`, `#eebbc3`, `#d4939d` | ok |
| [13](https://www.happyhues.co/palettes/13) | dark | `#0f0e17` | `#fffffe` | `#a7a9be` (8.27) | `#ff8906` / `#fffffe` (2.37) -> label `#000000` | `#fffffe`, `#e53170` | ok |
| [14](https://www.happyhues.co/palettes/14) | light | `#fffffe` | `#272343` | `#2d334a` (12.46) | `#ffd803` / `#272343` (10.7) | `#e3f6f5`, `#bae8e8` | ok |
| [15](https://www.happyhues.co/palettes/15) | light | `#faeee7` | `#33272a` | `#594a4e` (7.33) | `#ff8ba7` / `#33272a` (6.48) | `#fffffe`, `#33272a` | excluded: cream ground |
| [16](https://www.happyhues.co/palettes/16) | dark | `#55423d` | `#fffffe` | `#fff3ec` (8.63) | `#ffc0ad` / `#271c19` (10.57) | `#271c19`, `#ffc0ad`, `#9656a1` | excluded: violet; tertiary #9656a1 is violet: swap it |
| [17](https://www.happyhues.co/palettes/17) | light | `#fef6e4` | `#001858` | `#172c66` (12.28) | `#f582ae` / `#001858` (6.83) | `#f3d2c1`, `#fffffe`, `#f582ae` | excluded: cream ground |

Happy Hues also defines stroke, main, highlight, secondary and tertiary roles for illustrations; read them from `assets/palettes.json` (`roles`). Where an illustration role is violet the table says so: swap it for a hue from the same palette.

## 5. Searching the full library

```
python scripts/palette.py search --mood earth --mode dark --limit 8
python scripts/palette.py search --hue 25 --mode light          # palettes with a colour near hue 25 (OKLCH degrees)
python scripts/palette.py search --source happyhues
python scripts/palette.py search --mood food --all --include-flagged   # show everything, failures marked
python scripts/palette.py search --mood neon --json --limit 2   # full records
```
Moods: dark, neon, retro, earth, cool, warm, food, playful, wedding, popular (untagged). One row per usable palette and mode, sorted by Color Hunt likes. Hue guide (OKLCH): red ~25, orange ~55, yellow ~100, green ~145, teal ~185, blue ~250, magenta ~350.

The library is a snapshot of both sources taken on 2026-12-15; it does not update itself. The role and flag rules are stored in `assets/palettes.json` under `role_rules`.

## 6. Sources

- [Color Hunt](https://colorhunt.co) by Gal Shir: popular and tag feeds, retrieved 2026-12-15. Palettes are four colours without roles; roles here are assigned by rule.
- [Happy Hues](https://www.happyhues.co) by Mackenzie Child: palettes 1 to 17, retrieved 2026-12-15, roles as published.
