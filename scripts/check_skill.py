#!/usr/bin/env python3
"""Self-check for the zfr-web-design skill. Run after editing any file in it:

    python scripts/check_skill.py

Checks: SKILL.md frontmatter and length; every referenced file exists and every file is listed in
SKILL.md; hex codes are well formed; styles.md recipes pass contrast and avoid cream and violet;
stored palette contrast values are true; the questionnaire validates; no stale mood names; Instrument
Serif is only named where the skill warns against it.
"""
import json, math, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import palette as P  # noqa: E402

errs, notes = [], []
def err(m): errs.append(m)

skill = (ROOT / "SKILL.md").read_text(encoding="utf-8").replace("\r\n", "\n")
docs = {p.relative_to(ROOT).as_posix(): p.read_text(encoding="utf-8") for p in sorted((ROOT / "references").glob("*.md"))}

# 1. frontmatter and length
m = re.match(r"---\nname: (.+)\ndescription: (.+)\n---\n", skill)
if not m: err("SKILL.md: frontmatter must be name + description")
else:
    if m.group(1).strip() != "zfr-web-design": err("SKILL.md: name is not zfr-web-design")
    n = len(m.group(2).strip())
    if n > 1024: err(f"SKILL.md: description is {n} chars (max 1024)")
    notes.append(f"description {n}/1024 chars")
lines = skill.count("\n") + 1
if lines >= 500: err(f"SKILL.md: {lines} lines (keep under 500)")
notes.append(f"SKILL.md {lines} lines")

# 2. references exist, and every file is listed in SKILL.md
pat = re.compile(r"`((?:references|scripts|assets)/[A-Za-z0-9_.-]+)`")
for name, text in [("SKILL.md", skill)] + list(docs.items()):
    for ref in set(pat.findall(text)):
        if not (ROOT / ref).exists(): err(f"{name}: points to missing {ref}")
    for ref in set(re.findall(r"`([a-z0-9-]+\.md)`", text)):
        if ref != "SKILL.md" and ref != "DESIGN.md" and not (ROOT / "references" / ref).exists():
            err(f"{name}: points to missing references/{ref}")
for folder in ("references", "scripts", "assets"):
    for f in sorted((ROOT / folder).iterdir()):
        if f.is_dir() or f.suffix == ".pyc": continue
        if f"`{folder}/{f.name}`" not in skill: err(f"SKILL.md: {folder}/{f.name} is not listed")

# 3. hex codes are well formed (3, 6 or 8 digits)
for name, text in [("SKILL.md", skill)] + list(docs.items()):
    for h in re.findall(r"(?<![&\w])#([0-9a-fA-F]+)\b", text):
        if len(h) not in (3, 6, 8) and re.fullmatch(r"[0-9a-fA-F]+", h) and not h.isdigit():
            err(f"{name}: odd hex #{h}")

# 4. style recipes
styles = docs["references/styles.md"]
ids = re.findall(r"\*\*id\*\* `([a-z0-9-]+)`", styles)
if len(ids) != len(set(ids)): err("styles.md: duplicate style ids")
n_recipes = 0
for sid in ids:
    blk = re.search(r"\." + re.escape(sid) + r"-surface\s*\{([^}]*)\}", styles)
    if not blk: err(f"styles.md: {sid} has no .{sid}-surface recipe"); continue
    n_recipes += 1
    v = dict(re.findall(r"--([a-z-]+)\s*:\s*(#[0-9a-fA-F]{6})", blk.group(1)))
    for k in ("bg", "ink", "accent", "on-accent"):
        if k not in v: err(f"styles.md: {sid} surface lacks --{k} as a hex")
    if not all(k in v for k in ("bg", "ink", "accent", "on-accent")): continue
    c = lambda a, b: P.contrast(P.parse_hex(v[a]), P.parse_hex(v[b]))
    if c("ink", "bg") < 4.5: err(f"styles.md: {sid} ink on bg {c('ink','bg'):.2f} < 4.5")
    if c("on-accent", "accent") < 4.5: err(f"styles.md: {sid} on-accent {c('on-accent','accent'):.2f} < 4.5")
    edge_ok = c("accent", "bg") >= 3 or ("edge" in v and c("edge", "bg") >= 3)
    if not edge_ok: err(f"styles.md: {sid} accent (or --edge) on bg < 3")
    if "card-bg" in v and "card-ink" in v and c("card-ink", "card-bg") < 4.5:
        err(f"styles.md: {sid} card ink {c('card-ink','card-bg'):.2f} < 4.5")
    if "cream" in P.flags(P.parse_hex(v["bg"])): err(f"styles.md: {sid} bg is cream")
    for k in ("bg", "accent", "ink"):
        if "violet" in P.flags(P.parse_hex(v[k])): err(f"styles.md: {sid} --{k} is violet")
notes.append(f"{n_recipes} style recipes checked")
if re.search(r"(?i)\bdither", " ".join(re.findall(r"```css(.*?)```", styles, re.S))): err("styles.md: a recipe uses dithering")

# 5. palette library: stored contrast must not exceed the true value
lib = json.loads((ROOT / "assets" / "palettes.json").read_text(encoding="utf-8"))
bad = 0
for p in lib["palettes"]:
    if p["source"] == "happyhues":
        ro, cs = p["roles"], p.get("contrast", {})
        for key, (a, b) in {"headline_on_bg": ("headline", "background"), "paragraph_on_bg": ("paragraph", "background"),
                            "button_text_on_button": ("button_text", "button"), "button_on_bg": ("button", "background")}.items():
            if key in cs:
                true = math.floor(P.contrast(P.parse_hex(ro[a]), P.parse_hex(ro[b])) * 100) / 100
                if cs[key] > true + 1e-9: err(f"palettes.json: {p['id']} {key} stored {cs[key]} > true {true}")
        continue
    for mode, r in p.get("modes", {}).items():
        bg = P.parse_hex(r["bg"])
        pairs = [("text", "text_on_bg", bg), ("accent", "accent_on_bg", bg)]
        if "on_accent" in r: pairs.append(("on_accent", "on_accent_contrast", P.parse_hex(r["accent"])))
        for col, key, ground in pairs:
            if key not in r: continue
            true = math.floor(P.contrast(P.parse_hex(r[col]), ground) * 100) / 100
            if r[key] > true + 1e-9: bad += 1; err(f"palettes.json: {p['id']} {mode} {key} stored {r[key]} > true {true}")
moods = {m for p in lib["palettes"] for m in p.get("moods", [])}
if "soft" in moods: err("palettes.json: stale mood 'soft' (renamed wedding)")
if re.search(r"(?im)^#+ .*\bsoft\b", docs["references/palettes.md"]): err("palettes.md: stale 'soft' section")
notes.append(f"{len(lib['palettes'])} palettes checked")

# 6. questionnaire
r = subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / "questionnaire.py"), "validate"], capture_output=True, text=True, encoding="utf-8")
if r.returncode != 0: err("questionnaire validate failed:\n" + r.stdout + r.stderr)
else: notes.append("questionnaire: " + r.stdout.strip().splitlines()[-2])

# 7. Instrument Serif only where the skill warns against it
allowed = {"SKILL.md", "references/user-avoid-list.md", "references/anti-slop.md", "references/craft-floor.md",
           "references/redesign.md", "references/sources.md", "references/styles.md"}
for name, text in [("SKILL.md", skill)] + list(docs.items()) + [("assets/questionnaire.json", (ROOT / "assets" / "questionnaire.json").read_text(encoding="utf-8"))]:
    if "Instrument Serif" in text and name not in allowed: err(f"{name}: mentions Instrument Serif")

print("\n".join("  " + n for n in notes))
for e in errs: print("ERROR:", e)
print("OK" if not errs else f"{len(errs)} problem(s)")
sys.exit(1 if errs else 0)
