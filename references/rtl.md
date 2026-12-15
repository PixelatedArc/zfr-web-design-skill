# Right to left (Urdu, Arabic, Persian, Hebrew)

For any screen in these scripts, or any `dir="rtl"`. Where these rules differ from the rest of the skill, they win. Most RTL slop is an LTR screen with the words swapped, so fix direction first, then design. Adapted from unslop (CC BY 4.0).

## Direction

- The root carries `dir="rtl"` and the right `lang`: `<html lang="ur" dir="rtl">`, `lang="ar"`, `lang="fa"` or `lang="he"`.
- Use logical properties everywhere: `margin-inline-start`, `padding-inline-end`, `inset-inline-start`, `text-align: start`. In Tailwind: `ms-* me-* ps-* pe-* start-* end-* text-start rounded-s-*`. In Webflow, check each side value by hand.
- The whole screen mirrors: the sidebar on the right, the logo top right, the primary action of a pair first from the right, the back arrow pointing right.
- Progress bars, sliders and steppers fill from the right.
- Never flip containers with `scaleX(-1)`.

## Icons

- Mirror direction and order icons: arrows, chevrons, undo and redo, reply, send, sidebar toggles.
- Don't mirror real objects or universal signs: media controls, clocks, checkmarks, search, phones, download arrows, logos, or anything with Latin letters.

## Mixed text

- Latin words, numbers, code, emails and links inside RTL text go in `<bdi>` or `unicode-bidi: isolate`. Signed numbers like `+12%` go in `<bdi dir="ltr">`.
- Inputs for email, URLs, phone numbers and codes stay `dir="ltr"`.

## Numbers

- Use one digit system per screen, never mixed: Western 0–9, Arabic-Indic ٠–٩, or Persian/Urdu ۰–۹.
- Format with `Intl.NumberFormat` (`"ur-PK"`, `"ar-EG"`, `"fa-IR"`).

## Type

| Script / character | Family | Notes |
|---|---|---|
| Urdu reading text | Noto Nastaliq Urdu | Nastaliq needs generous line height (2 or more) and is never set small |
| Urdu UI, headings | Noto Sans Arabic, or a Naskh face | Naskh is easier at UI sizes than Nastaliq |
| Arabic, technical or calm | IBM Plex Sans Arabic | |
| Arabic, warm or modern | Readex Pro | |
| Arabic, traditional or literary | Noto Naskh Arabic, Amiri | |
| Persian | Vazirmatn | |
| Hebrew | Noto Sans Hebrew, Heebo, Rubik | |

- Cairo and Tajawal on everything are the Arabic equivalent of Inter that nobody chose. Keep them only for a real brand.
- Letter spacing is always 0. No capitals and no italic: hierarchy comes from size, weight and colour.
- Body text 15–17, captions no smaller than 13. Line height 1.6–1.8 for body (more for Nastaliq), 1.3–1.4 for headings.
- No justified short text and no tatweel (ـ) stretching. Align to start.

## Copy

- Use the script's own punctuation: `،` `؛` `؟`.
- The copy rules still hold: no exclamation marks, no greeting headlines, no hype words in any language.
- Copy that reads as translated gets rewritten in one register.
- Quranic verses, hadith, poetry and quotations are copied exactly from a verified source the user names, never rewritten or invented. Set them in a reading face, with no gradient, glow or animation.
