# Design questionnaire

A multiple-choice interview that sets the design direction before anything is drawn. The questions live in `assets/questionnaire.json`; `scripts/questionnaire.py` prints them as ready-made `AskUserQuestion` calls. The answers fill the direction card in SKILL.md step 2.

## When to run it

- **The user asks for it** ("ask me questions", "give me the questionnaire", "quiz me on the design", "MCQs about the direction"). Run it.
- **A new project with no brief about the look.** Offer it in one line: "Want the quick design questionnaire (about 4 questions) before I propose a direction?" If they say no, or "just do it", work from the brief.
- **Skip it** when the user has already pinned the look, palette and type, or the task is a small fix. Never ask a question the user has already answered in their message: drop it and record their answer.

## Modes

| Mode | Rounds | Use when |
|---|---|---|
| `quick` | 1 round (target, starting point, look, theme) + the redesign follow-up | small jobs; the user wants to move fast |
| `standard` (default) | project, personality, colour + follow-ups (redesign amount, style family, style) | most new projects |
| `deep` | everything in standard, then palette picks, type and layout, details, 3D and motion, references | big projects, brand-new brands, the user says "ask me everything" |

The user may name a mode ("deep questionnaire"). If they don't, use standard.

## How to run it

Script paths are relative to this skill's folder, not the user's project: run them with the full path, `python "<skill dir>/scripts/questionnaire.py" ...`.

1. List the rounds: `python "<skill dir>/scripts/questionnaire.py" rounds --mode standard`.
2. For each round, in order, print its payload with **all** answers so far:
   `python "<skill dir>/scripts/questionnaire.py" ask personality --answers '<answers JSON>'`
   The answers JSON can be AskUserQuestion's own answers (keyed by the question text), merged across rounds, or keyed by question id (the output's `question_ids`, or `[id]` in `show`). Values are the option label, a list of labels, or comma-separated labels; "(Recommended)" is ignored when matching. Pass every earlier answer each time: follow-ups such as the redesign amount and the style questions depend on them.
3. Pass `AskUserQuestion` from the output to the AskUserQuestion tool unchanged. It already respects the limits (4 questions a call, 2–4 options, 12-character headers, previews only on single-choice questions). "Other" is added by the tool; never add it yourself.
4. `skipped_conditions_not_met` lists follow-ups that don't apply (for example the style questions when the user didn't pick "Pick a named style"). If the round has nothing left, go to the next.
5. `build_then_ask` (palette picks): run the `palette.py search` commands it describes, pick three palettes that fit the world and differ from each other, check them with `palette.py roles`, then ask them as one AskUserQuestion with a fourth option "Derive from brand". Previews show each role's hex and the ratio bars.
6. `ask_in_chat` (references, extra things to avoid): ask in a normal message; these need free text and links.
7. When the user answers "Other" with typed text, read it as follows:
   - **A style name** (Japandi, Y2K, Memphis, chrome, pixel art...): find its id in `references/styles.md`. The style questions name the other styles in the question text so the user knows they can type them.
   - **A style in section 9 of styles.md** (vaporwave, aurora mesh, glitch, holographic, dither, grunge, millennial beige, Material purple): say briefly that it conflicts with their avoid list, name what in it conflicts, and offer the nearest allowed style. If they insist, their words win (order of authority, level 1), and you note it on the card.
   - **A percentage** for the redesign amount: use it exactly as the change budget (`references/redesign.md`).
   - **Hex codes or brand colours**: use them as the palette and check them with `palette.py roles`.
   - **Anything else**: use it as written and say how you read it on the card.
8. If AskUserQuestion is not available (another client, a subagent), print `python "<skill dir>/scripts/questionnaire.py" show --mode <mode>` and ask the user to reply with letters, for example "1b 2a 3c".

Don't explain every option in prose before asking: the tool shows the descriptions. Between rounds, one short line is enough ("Got it, now colour.").

## From answers to the direction card

Each question has a `maps_to` field naming the card line it fills.

| Card line | Questions | How the answers are used |
|---|---|---|
| Build target | Output | Code → build and render; Webflow → hand off to the Webflow skill; Figma → `references/figma.md`; Figma, then code → Figma first, then code from the same tokens |
| Path | Starting | New → run steps 1–7; Redesign → `references/redesign.md`; Fix an AI build → `references/fix-existing.md`; Extend → copy the Home page's patterns, invent only for gaps |
| Change budget | Change, Must keep | The percentage and the kept dimensions, in the format in `redesign.md` |
| Mode | Surface | Landing → Persuade; multi-page → Persuade plus Read; App → Operate; Portfolio → Experience |
| Thesis | Main goal | The one job the first viewport must do |
| Character | Tone, Price feel | Turn the two answers into three concrete words (not the banned ones) |
| World | Era, references, Look route = From your product | Seeds the seven candidates in step 1; the era narrows them |
| Style | Look route, Family, Style, Layout, Density | A named style id from `styles.md`; or "derived" when the route is From your product |
| Palette | Theme, Ratio, Mood, Harmony, Palette | Strategy + ratio (`references/color-system.md`), mode, hues and the chosen palette |
| Type | Type voice, Headlines | The voice and scale; you still choose the actual faces, with a reason |
| Details | Corners, Depth, Icons | Radius scale, elevation approach, icon style (always SVG) |
| Imagery | Imagery, 3D, 3D kind | What the bright moment is made of; the 3D id from `styles.md` section 7 |
| Motion | Motion, Motion feel | Amount and easing family (`references/motion.md`) |
| Refuses | Avoid, plus the avoid list | Extra refusals from the user |

Answers that conflict with each other are normal (for example "Luxury" with "Pill & bubbly"). Don't silently drop one: make both work if you can and say how on the card, or ask one follow-up question.

## Rules that still apply

- The user's picks rank as level 1 in the order of authority. If they pick a style, its defining features stay, even ones the skill normally treats as AI tells (neo-brutalism's offset shadows, bento's tiles, glassmorphism's blur).
- Avoid-list items that **don't** define the chosen style still apply. Neo-brutalism doesn't need arrows on every button; glass doesn't need a glow behind the hero.
- "From your product" (the recommended look route) still runs the full world search in step 1. A named style is a vocabulary; the world still picks the hues, imagery and signature inside it.
- Cream grounds and violet are excluded from the palette library by default; if the user types them, their words win.
- Sections never fade in on scroll, whatever motion level is chosen.

## Editing the questionnaire

`assets/questionnaire.json` holds the questions, rounds and modes. After any change (only when the user asks for one), run `python "<skill dir>/scripts/questionnaire.py" validate`. It checks the AskUserQuestion limits, that every style id exists in `styles.md`, that every style and every library mood can be reached in deep mode, that every follow-up's condition points to a real question and option asked earlier, and that no pick-any question has previews. Add a style to `styles.md` and the validator will report it as unreachable until a question offers it.
