# Motion

Motion is material, not garnish. One orchestrated moment lands harder than scattered effects. Fade-and-rise on every section is the most common AI tell in motion.

## Decide whether it should move at all

| How often the user sees it | Decision |
|---|---|
| 100+ times a day (keyboard actions, command palette) | No animation |
| Tens of times a day (hover, list navigation) | Instant or under 150ms, colour or opacity only |
| Occasionally (modals, drawers, toasts, menus) | Standard motion |
| Rarely (first load, onboarding, a hero moment, success) | Room for one crafted moment |

Every animation needs an answer to "why does this move?" Valid answers: it shows where something came from or went, it confirms an action, it explains how the product works, or it softens a change that would otherwise jar. "It looks cool" is valid only for a rare moment.

## Easing

- Entering or exiting: ease-out. Moving on screen: ease-in-out. Colour or hover: ease. Constant motion: linear.
- Never use ease-in for UI. It delays the moment the user is watching.
- Built-in CSS curves are weak. Use stronger ones:
  ```css
  --ease-out: cubic-bezier(0.23, 1, 0.32, 1);
  --ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);
  --ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);
  ```
- Pick one family per project and stick to it.

## Duration

| Element | Duration |
|---|---|
| Press feedback | 100–160ms |
| Hover, toggles | 120–180ms |
| Tooltips, small popovers | 125–200ms |
| Dropdowns, menus | 150–250ms |
| Modals, drawers, sheets | 200–500ms |
| Hero entrance | 400–900ms total, staggered |
| Explanatory marketing motion | as long as the story needs |

Exits are faster and softer than entrances.

## Craft rules

- Animate `transform`, `opacity`, `filter` and `clip-path`. Never animate width, height, top, left or margins.
- Never use `transition: all`. Name the properties.
- Use CSS transitions for interactive state, because they can be interrupted. Use keyframes only for one-off sequences.
- Never appear from `scale(0)`. Start at `scale(0.95)` with `opacity: 0`.
- Popovers scale from their trigger (`transform-origin` at the trigger). Modals stay centred.
- Rise on enter 6–16px, never full-height slides.
- Stagger 40–80ms between items, at most about six items.
- Use `blur(4px)` into 0 to hide imperfect crossfades, and for icon swaps (scale 0.25 to 1, opacity 0 to 1).
- `@starting-style` gives CSS-only enter transitions.
- `clip-path: inset()` gives clean reveals, tab indicators and image wipes.
- After the first tooltip opens, skip the delay on the next ones.
- Springs are fine for drag and gestures. Keep bounce at 0 unless the world is playful.
- Use `will-change` only to fix first-frame stutter, and only on transform or opacity.

## Page-level

- One entrance on load: the hero's parts in sequence. After that, content is simply there. Don't fade in cards as they scroll.
- Scroll-linked motion only inside one dedicated moment section (a pinned product reveal, for example), never on text paragraphs.
- No looping decoration (pulse, float, shimmer, breathing glow). Not even for "live" status dots: the user bans pulsing dots.
- Anything that moves for more than 5 seconds needs a pause control.

## Accessibility

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: .01ms !important; animation-iteration-count: 1 !important; transition-duration: .01ms !important; scroll-behavior: auto !important; }
}
```

Content must be visible by default. Never hide content until a script animates it in. Motion is never the only feedback: pair it with a colour, icon or label change.

## Review it slowly

Replay motion at 10% speed (DevTools → Animations). What feels off at 10% is subtly wrong at full speed.
