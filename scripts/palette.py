#!/usr/bin/env python3
"""Colour tools for the ZFR Web Design skill. Python 3 standard library only.

Commands
  check   HEX [HEX ...]                 Contrast table for every pair, plus flags (cream, violet, near-grey).
  roles   bg=HEX text=HEX accent=HEX [name=HEX ...]
                                        Contrast of each role against bg, and the best text colour on the accent.
  harmony HEX --scheme NAME             Palette from one colour: mono, analogous, complementary,
                                        split, triadic, tetradic. Hue turns in OKLCH, kept in sRGB gamut.
  ink     HEX [--target 7]              A text colour in the same hue as HEX that reaches the target
                                        contrast on HEX (dark on light grounds, light on dark grounds).
  ratio   IMAGE.png [--target 60,30,10] [--top 6]
                                        Share of screen area per colour family in a PNG screenshot,
                                        compared with a target split.
  search  [--mood M] [--mode light|dark] [--hue H] [--source colorhunt|happyhues]
          [--limit N] [--include-flagged] [--all] [--json]
                                        Search the palette library in ../assets/palettes.json.
                                        Moods: dark neon retro earth cool warm food playful wedding popular
                                        (roles = Happy Hues). One row per usable palette+mode; flagged
                                        grounds and failing contrast are hidden unless asked for.

Contrast follows WCAG 2.x: 4.5 body text, 3.0 large text and UI parts.
"""
import argparse, json, math, os, struct, sys, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
LIBRARY = os.path.join(HERE, "..", "assets", "palettes.json")

# ---------- conversions ----------

def parse_hex(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6 or any(c not in "0123456789abcdefABCDEF" for c in h):
        raise ValueError(f"not a hex colour: {h!r}")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def to_hex(rgb):
    return "#" + "".join(f"{max(0, min(255, round(c))):02x}" for c in rgb)

def _lin(c):
    c /= 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def _delin(c):
    c = 12.92 * c if c <= 0.0031308 else 1.055 * (c ** (1 / 2.4)) - 0.055
    return c * 255.0

def luminance(rgb):
    r, g, b = (_lin(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)

def rgb_to_oklch(rgb):
    r, g, b = (_lin(c) for c in rgb)
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l_, m_, s_ = (math.copysign(abs(v) ** (1 / 3), v) for v in (l, m, s))
    L = 0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_
    A = 1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_
    B = 0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_
    C = math.hypot(A, B)
    H = math.degrees(math.atan2(B, A)) % 360
    return L, C, H

def _oklch_to_lin(L, C, H):
    A = C * math.cos(math.radians(H))
    B = C * math.sin(math.radians(H))
    l_ = L + 0.3963377774 * A + 0.2158037573 * B
    m_ = L - 0.1055613458 * A - 0.0638541728 * B
    s_ = L - 0.0894841775 * A - 1.2914855480 * B
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    r = 4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
    g = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s
    b = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s
    return r, g, b

def oklch_to_rgb(L, C, H):
    """Convert, reducing chroma until the colour fits in sRGB."""
    L = max(0.0, min(1.0, L))
    lo, hi = 0.0, C
    rgb = _oklch_to_lin(L, C, H)
    if all(-1e-6 <= v <= 1 + 1e-6 for v in rgb):
        return tuple(_delin(min(1, max(0, v))) for v in rgb)
    for _ in range(30):
        mid = (lo + hi) / 2
        rgb = _oklch_to_lin(L, mid, H)
        if all(-1e-6 <= v <= 1 + 1e-6 for v in rgb):
            lo = mid
        else:
            hi = mid
    rgb = _oklch_to_lin(L, lo, H)
    return tuple(_delin(min(1, max(0, v))) for v in rgb)

# ---------- flags ----------

def flags(rgb):
    L, C, H = rgb_to_oklch(rgb)
    out = []
    if 40 <= H <= 115 and ((L >= 0.82 and 0.004 <= C <= 0.12) or (L >= 0.92 and 0.004 <= C <= 0.16)):
        out.append("cream")        # user avoid-list: cream, ivory, beige, tan, parchment, pale lemon, yellow-cast off-white
    if C >= 0.045 and 280 <= H <= 330:
        out.append("violet")       # the default AI accent; fine only if the brand really is violet
    if 0.30 <= L <= 0.88 and C < 0.012:
        out.append("plain-grey")   # a mid grey that reads unchosen; tint toward the world
    return out

def describe(rgb):
    L, C, H = rgb_to_oklch(rgb)
    return f"oklch({L:.3f} {C:.3f} {H:.0f})"

# ---------- helpers ----------

def best_text_on(rgb):
    w, k = contrast(rgb, (255, 255, 255)), contrast(rgb, (0, 0, 0))
    return ("#ffffff", w) if w >= k else ("#000000", k)

def ink_for(bg, target=7.0):
    L, C, H = rgb_to_oklch(bg)
    dark_ground = luminance(bg) < 0.18
    best = None
    steps = [i / 200 for i in range(201)]
    for t in (steps if dark_ground else list(reversed(steps))):
        cand = oklch_to_rgb(t, min(C, 0.06), H)
        cr = contrast(cand, bg)
        if cr >= target:
            # nearest lightness to the ground that still passes keeps the hue's character
            best = cand
            break
    if best is None:
        best = (255, 255, 255) if dark_ground else (0, 0, 0)
    return best, contrast(best, bg)

def rating(cr):
    if cr >= 7: return "AAA"
    if cr >= 4.5: return "AA text"
    if cr >= 3: return "large text / UI only"
    return "FAIL"

# ---------- PNG reader (8-bit, non-interlaced RGB/RGBA/grey) ----------

def read_png(path):
    with open(path, "rb") as f:
        data = f.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG")
    pos, idat, w = 8, b"", None
    while pos < len(data):
        n = struct.unpack(">I", data[pos:pos + 4])[0]
        typ = data[pos + 4:pos + 8]
        body = data[pos + 8:pos + 8 + n]
        if typ == b"IHDR":
            w, h, depth, ctype, _, _, inter = struct.unpack(">IIBBBBB", body)
            if depth != 8 or inter != 0 or ctype not in (0, 2, 4, 6):
                raise ValueError("only 8-bit non-interlaced grey/RGB/RGBA PNGs are supported")
        elif typ == b"IDAT":
            idat += body
        elif typ == b"IEND":
            break
        pos += 12 + n
    bpp = {0: 1, 2: 3, 4: 2, 6: 4}[ctype]
    raw = zlib.decompress(idat)
    stride = w * bpp
    rows, prev, i = [], bytearray(stride), 0
    for _ in range(h):
        ft = raw[i]; i += 1
        line = bytearray(raw[i:i + stride]); i += stride
        for x in range(stride):
            a = line[x - bpp] if x >= bpp else 0
            b = prev[x]
            c = prev[x - bpp] if x >= bpp else 0
            if ft == 1: line[x] = (line[x] + a) & 255
            elif ft == 2: line[x] = (line[x] + b) & 255
            elif ft == 3: line[x] = (line[x] + (a + b) // 2) & 255
            elif ft == 4:
                p = a + b - c; pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                pr = a if pa <= pb and pa <= pc else (b if pb <= pc else c)
                line[x] = (line[x] + pr) & 255
        rows.append(line); prev = line
    return w, h, bpp, rows

def colour_shares(path, step=2):
    w, h, bpp, rows = read_png(path)
    buckets = {}
    for y in range(0, h, step):
        row = rows[y]
        for x in range(0, w, step):
            o = x * bpp
            if bpp >= 3:
                px = (row[o], row[o + 1], row[o + 2])
            else:
                px = (row[o],) * 3
            key = tuple(c // 16 for c in px)  # 4096 bins
            b = buckets.setdefault(key, [0, 0, 0, 0])
            b[0] += 1; b[1] += px[0]; b[2] += px[1]; b[3] += px[2]
    # merge bins whose average colours sit close in OKLab
    items = sorted(buckets.values(), key=lambda b: -b[0])
    clusters = []
    for n, r, g, bl in items:
        rgb = (r / n, g / n, bl / n)
        L, C, H = rgb_to_oklch(rgb)
        a, b2 = C * math.cos(math.radians(H)), C * math.sin(math.radians(H))
        for cl in clusters:
            if math.dist((L, a, b2), cl["lab"]) < 0.08:
                cl["n"] += n
                break
        else:
            clusters.append({"lab": (L, a, b2), "rgb": rgb, "n": n})
    total = sum(c["n"] for c in clusters)
    return [(to_hex(c["rgb"]), c["n"] / total) for c in sorted(clusters, key=lambda c: -c["n"])]

# ---------- commands ----------

def cmd_check(args):
    cols = [(h, parse_hex(h)) for h in args.hex]
    for h, rgb in cols:
        f = flags(rgb)
        print(f"{to_hex(rgb)}  {describe(rgb)}  {'FLAGS: ' + ', '.join(f) if f else ''}")
    print()
    for i in range(len(cols)):
        for j in range(i + 1, len(cols)):
            cr = contrast(cols[i][1], cols[j][1])
            print(f"{to_hex(cols[i][1])} / {to_hex(cols[j][1])}  {cr:5.2f}  {rating(cr)}")

def cmd_roles(args):
    roles = {}
    for item in args.pairs:
        k, _, v = item.partition("=")
        roles[k] = parse_hex(v)
    if "bg" not in roles:
        sys.exit("roles needs bg=HEX")
    bg = roles["bg"]
    print(f"bg {to_hex(bg)} {describe(bg)} {' '.join(flags(bg))}")
    for k, v in roles.items():
        if k == "bg": continue
        cr = contrast(v, bg)
        print(f"{k:10} {to_hex(v)} on bg  {cr:5.2f}  {rating(cr)}  {' '.join(flags(v))}")
    if "accent" in roles:
        t, cr = best_text_on(roles["accent"])
        print(f"best text on accent: {t}  {cr:.2f}  {rating(cr)}")

def cmd_harmony(args):
    L, C, H = rgb_to_oklch(parse_hex(args.hex))
    turns = {
        "mono": [0, 0, 0, 0, 0],
        "analogous": [-30, 0, 30],
        "complementary": [0, 180],
        "split": [0, 150, 210],
        "triadic": [0, 120, 240],
        "tetradic": [0, 90, 180, 270],
    }[args.scheme]
    print(f"base {to_hex(parse_hex(args.hex))} {describe(parse_hex(args.hex))}")
    if args.scheme == "mono":
        for t in (0.97, 0.88, 0.70, L, 0.45, 0.25, 0.15):
            rgb = oklch_to_rgb(t, C * (0.35 if t > 0.85 or t < 0.2 else 1), H)
            print(f"  {to_hex(rgb)}  {describe(rgb)}")
        return
    for t in turns:
        rgb = oklch_to_rgb(L, C, (H + t) % 360)
        print(f"  {t:+4d}°  {to_hex(rgb)}  {describe(rgb)}  {' '.join(flags(rgb))}")

def cmd_ink(args):
    bg = parse_hex(args.hex)
    rgb, cr = ink_for(bg, args.target)
    print(f"{to_hex(rgb)}  on {to_hex(bg)}  {cr:.2f}  {rating(cr)}")

def cmd_ratio(args):
    shares = colour_shares(args.image)
    print("colour   share")
    for h, s in shares[: args.top]:
        print(f"{h}  {s * 100:5.1f}%  {' '.join(flags(parse_hex(h)))}")
    if args.target:
        target = [float(x) for x in args.target.split(",")]
        got = [s * 100 for _, s in shares[: len(target)]]
        print("\ntarget vs measured (largest colour families, in order):")
        for t, g in zip(target, got):
            print(f"  {t:5.1f}%  vs  {g:5.1f}%   {'ok' if abs(t - g) <= max(8, t * 0.25) else 'off'}")
        print("Text, photos and anti-aliasing add small families; judge the top shares, not exact numbers.")

def cmd_search(args):
    with open(LIBRARY, encoding="utf-8") as f:
        lib = json.load(f)
    # One row per usable (palette, mode). Happy Hues entries come with fixed roles; Color Hunt
    # entries have roles assigned per mode by build rules (see role_rules in the library).
    rows = []
    for p in lib["palettes"]:
        if args.source and p["source"] != args.source: continue
        if args.mood and args.mood not in p.get("moods", []) and not (args.mood == "roles" and p["source"] == "happyhues"): continue
        if args.hue is not None:
            hs = [rgb_to_oklch(parse_hex(c))[2] for c in p["colors"] if rgb_to_oklch(parse_hex(c))[1] >= 0.03]
            if not any(min(abs(h - args.hue), 360 - abs(h - args.hue)) <= 25 for h in hs): continue
        if p["source"] == "happyhues":
            if args.mode and p.get("mode") != args.mode: continue
            if p.get("flags") and not args.include_flagged: continue
            r, c = p["roles"], p["contrast"]
            btxt = p["fixes"].get("button_text", r["button_text"])
            ok = c["headline_on_bg"] >= 4.5 and (c["paragraph_on_bg"] >= 4.5 or "paragraph" in p["fixes"])
            rows.append((p, p.get("mode", ""), r["background"], r["headline"], r["button"], btxt, "-",
                         c["paragraph_on_bg"], c["button_on_bg"], ok, p.get("flags", []) + p.get("notes", [])))
            continue
        for mode, m in p.get("modes", {}).items():
            if not m or (args.mode and mode != args.mode): continue
            if m["flags"] and not args.include_flagged: continue
            ok = m["text_on_bg"] >= 4.5 and m["accent_on_bg"] >= 3.0 and m["on_accent_contrast"] >= 4.5
            if not ok and not args.all: continue
            rows.append((p, mode, m["bg"], m["text"], m["accent"], m["on_accent"], m["secondary"],
                         m["text_on_bg"], m["accent_on_bg"], ok, m["flags"] + (["text derived"] if m["text_derived"] else [])))
    rows.sort(key=lambda r: -r[0].get("likes", 0))
    if args.json:
        for r in rows[: args.limit]: print(json.dumps(r[0], ensure_ascii=False))
    else:
        print(f"{'id':30} {'mode':5} {'bg':8} {'text':8} {'accent':8} {'on-acc':8} {'second':8} {'text':>5} {'acc':>5}  notes")
        for p, mode, bg, tx, ac, on, se, ct, ca, ok, notes in rows[: args.limit]:
            note = ("" if ok else "FAILS CONTRAST; ") + ", ".join(notes)
            print(f"{p['id'][:30]:30} {mode:5} {bg:8} {tx:8} {ac:8} {on:8} {se:8} {ct:5.2f} {ca:5.2f}  {note}")
    print(f"\n{len(rows)} matches (showing {min(len(rows), args.limit)}). Columns 'text' and 'acc' are contrast on bg.", file=sys.stderr)

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("check"); p.add_argument("hex", nargs="+"); p.set_defaults(fn=cmd_check)
    p = sp.add_parser("roles"); p.add_argument("pairs", nargs="+"); p.set_defaults(fn=cmd_roles)
    p = sp.add_parser("harmony"); p.add_argument("hex")
    p.add_argument("--scheme", required=True, choices=["mono", "analogous", "complementary", "split", "triadic", "tetradic"])
    p.set_defaults(fn=cmd_harmony)
    p = sp.add_parser("ink"); p.add_argument("hex"); p.add_argument("--target", type=float, default=7.0); p.set_defaults(fn=cmd_ink)
    p = sp.add_parser("ratio"); p.add_argument("image"); p.add_argument("--target"); p.add_argument("--top", type=int, default=6); p.set_defaults(fn=cmd_ratio)
    p = sp.add_parser("search"); p.add_argument("--mood"); p.add_argument("--mode", choices=["light", "dark"])
    p.add_argument("--hue", type=float); p.add_argument("--limit", type=int, default=10)
    p.add_argument("--source", choices=["colorhunt", "happyhues"])
    p.add_argument("--include-flagged", action="store_true", help="also show cream / violet / plain-grey grounds")
    p.add_argument("--all", action="store_true", help="also show modes that fail contrast")
    p.add_argument("--json", action="store_true", help="print full library records"); p.set_defaults(fn=cmd_search)
    a = ap.parse_args()
    a.fn(a)

if __name__ == "__main__":
    main()
