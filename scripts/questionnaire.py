#!/usr/bin/env python3
"""Design questionnaire for the ZFR Web Design skill.

Commands
  validate                     check assets/questionnaire.json against the AskUserQuestion limits,
                               references/styles.md ids and the palette library moods
  show [--mode quick|standard|deep]
                               print the questionnaire as plain text (for chat or review)
  ask ROUND [--answers JSON]   print the AskUserQuestion payload for one round. --answers holds all
                               answers so far, keyed by question id or by the exact question text (so
                               AskUserQuestion's answers can be merged and passed straight in); values are
                               a label, a list of labels, or comma-separated labels. Conditional
                               questions whose condition is not met are left out.
  rounds [--mode M]            list the round ids of a mode in order

Run from anywhere with the full path: python "<skill dir>/scripts/questionnaire.py" validate
"""
import argparse, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QFILE = ROOT / "assets" / "questionnaire.json"
STYLES = ROOT / "references" / "styles.md"
PALETTES = ROOT / "assets" / "palettes.json"

def load():
    return json.loads(QFILE.read_text(encoding="utf-8"))

def style_ids():
    text = STYLES.read_text(encoding="utf-8")
    ids = set(re.findall(r"\*\*id\*\* `([a-z0-9-]+)`", text))
    ids |= set(re.findall(r"^\| `(3d-[a-z0-9-]+)` \|", text, re.M))
    return ids

def library_moods():
    d = json.loads(PALETTES.read_text(encoding="utf-8"))
    return {m for p in d["palettes"] for m in p.get("moods", [])} - {"roles", "popular"}

def strip_label(label):
    return label.replace("(Recommended)", "").strip()

def normalise_answers(answers, Q):
    """Accept answers keyed by question id or by the exact question text (as AskUserQuestion returns them).
    Values may be a label, a list of labels, or a comma-separated string of labels."""
    by_text = {q["question"].strip(): qid for qid, q in Q.items()}
    out = {}
    for k, v in answers.items():
        qid = k if k in Q else by_text.get(k.strip())
        if qid is None: continue
        vals = v if isinstance(v, list) else [v]
        labels = {strip_label(o["label"]) for o in Q[qid].get("options", [])}
        flat = []
        for x in vals:
            x = strip_label(str(x))
            flat += [x] if x in labels or "," not in x else [p.strip() for p in x.split(",")]
        out[qid] = flat
    return out

def condition_met(q, answers):
    w = q.get("when")
    if not w: return True
    got = answers.get(w["question"])
    if not got: return False
    want = {strip_label(x) for x in w["in"]}
    return any(strip_label(g) in want for g in got)

# ---------------------------------------------------------------- validate
def cmd_validate(_a):
    d = load(); Q = d["questions"]; L = d["limits"]; errs = []; warn = []
    sids = style_ids(); reached = set(); moods = library_moods()
    for rid_round in d["rounds"]:
        rid = rid_round["id"]
        if len(rid_round["questions"]) > L["questions_per_round"]:
            errs.append(f"round {rid}: {len(rid_round['questions'])} questions > {L['questions_per_round']}")
        heads = set()
        for qid in rid_round["questions"]:
            if qid not in Q: errs.append(f"round {rid}: unknown question {qid}"); continue
            q = Q[qid]
            if not q.get("when") and not q.get("free_text") and not q.get("dynamic"):
                if q["header"] in heads: warn.append(f"round {rid}: header '{q['header']}' repeats")
                heads.add(q["header"])
    rids = {r["id"] for r in d["rounds"]}
    for m, md in d["modes"].items():
        for r in md["rounds"]:
            if r not in rids: errs.append(f"mode {m}: unknown round {r}")
    in_rounds = {qid for r in d["rounds"] for qid in r["questions"]}
    for qid, q in Q.items():
        p = f"question {qid}"
        if qid not in in_rounds: errs.append(f"{p}: not in any round")
        if len(q["header"]) > L["header_max_chars"]: errs.append(f"{p}: header '{q['header']}' > {L['header_max_chars']} chars")
        if not q.get("question", "").strip(): errs.append(f"{p}: empty question")
        if not q.get("maps_to"): errs.append(f"{p}: no maps_to")
        if q.get("free_text"):
            if q.get("options"): errs.append(f"{p}: free_text question has options")
            continue
        if q.get("dynamic"):
            if q.get("options"): errs.append(f"{p}: dynamic question should not list fixed options")
            continue
        opts = q["options"]
        if not L["options_min"] <= len(opts) <= L["options_max"]:
            errs.append(f"{p}: {len(opts)} options (allowed {L['options_min']}-{L['options_max']})")
        if not q["question"].rstrip().endswith(("?", ")", ".")): warn.append(f"{p}: question text should end with '?'")
        labels = [o["label"] for o in opts]
        if len(set(labels)) != len(labels): errs.append(f"{p}: duplicate labels")
        for i, o in enumerate(opts):
            lab = o["label"]
            if len(lab.split()) > L["label_max_words"]: errs.append(f"{p}: label '{lab}' > {L['label_max_words']} words")
            if lab.strip().lower() in ("other", "other..."): errs.append(f"{p}: 'Other' is added automatically")
            if "(Recommended)" in lab and i != 0: errs.append(f"{p}: recommended option '{lab}' must be first")
            if not o.get("description", "").strip(): errs.append(f"{p}: option '{lab}' has no description")
            if o.get("preview") and q.get("multiSelect"): errs.append(f"{p}: previews are not allowed on multiSelect")
            for s in o.get("styles", []):
                if s not in sids: errs.append(f"{p}: option '{lab}' style id '{s}' not in styles.md")
                reached.add(s)
            for m in o.get("moods", []):
                if m not in moods: errs.append(f"{p}: mood '{m}' not in palette library")
        previews = [bool(o.get("preview")) for o in opts]
        if any(previews) and not all(previews) and qid not in ("quick_look",):
            warn.append(f"{p}: only some options have previews")
        for t in q.get("typeable", []):
            if t["id"] not in sids: errs.append(f"{p}: typeable id '{t['id']}' not in styles.md")
            if t["name"].lower() not in q["question"].lower(): errs.append(f"{p}: typeable '{t['name']}' not named in the question text")
            reached.add(t["id"])
        for m in q.get("typeable_moods", []):
            if m not in moods: errs.append(f"{p}: typeable mood '{m}' not in palette library")
            if m not in q["question"]: errs.append(f"{p}: typeable mood '{m}' not named in the question text")
        if q.get("when"):
            w = q["when"]; tq = Q.get(w["question"])
            if not tq: errs.append(f"{p}: when points to unknown question {w['question']}")
            else:
                tl = {o["label"] for o in tq.get("options", [])}
                for v in w["in"]:
                    if v not in tl: errs.append(f"{p}: when value '{v}' is not an option of {w['question']}")
                # the target must be asked in an earlier or the same round of every mode that asks this question
                for m, md in d["modes"].items():
                    order = [qq for r in md["rounds"] for qq in next(x for x in d["rounds"] if x["id"] == r)["questions"]]
                    if qid in order and w["question"] not in order[:order.index(qid)]:
                        errs.append(f"{p}: in mode {m} it depends on {w['question']}, which is not asked before it")
    if d["modes"].get("deep"):
        deep_q = {qq for r in d["modes"]["deep"]["rounds"] for qq in next(x for x in d["rounds"] if x["id"] == r)["questions"]}
        reach_deep = set()
        for qid in deep_q:
            q = Q[qid]
            for o in q.get("options", []): reach_deep |= set(o.get("styles", []))
            reach_deep |= {t["id"] for t in q.get("typeable", [])}
        missing = sids - reach_deep
        if missing: errs.append(f"deep mode cannot reach style ids: {sorted(missing)}")
        lib_missing = moods - {m for qid in deep_q for o in Q[qid].get("options", []) for m in o.get("moods", [])} - {m for qid in deep_q for m in Q[qid].get("typeable_moods", [])}
        if lib_missing: errs.append(f"deep mode cannot reach moods: {sorted(lib_missing)}")
    for w_ in warn: print("warn:", w_)
    for e in errs: print("ERROR:", e)
    n_opts = sum(len(q.get("options", [])) for q in Q.values())
    print(f"{len(Q)} questions, {n_opts} options, {len(d['rounds'])} rounds; styles reached {len(reached)}/{len(sids)}; moods {len(moods)}")
    print("OK" if not errs else f"{len(errs)} error(s)")
    return 1 if errs else 0

# ---------------------------------------------------------------- show
def cmd_show(a):
    d = load(); Q = d["questions"]
    rounds = d["modes"][a.mode]["rounds"]
    print(f"Design questionnaire, {a.mode} mode: {d['modes'][a.mode]['description']}\n")
    for i, rid in enumerate(rounds, 1):
        r = next(x for x in d["rounds"] if x["id"] == rid)
        print(f"Round {i}: {r['title']}")
        for qid in r["questions"]:
            q = Q[qid]
            cond = ""
            if q.get("when"): cond = f"  [only if {q['when']['question']} = {' / '.join(q['when']['in'])}]"
            kind = " (pick any)" if q.get("multiSelect") else ""
            print(f"  [{qid}] {q['header']}: {q['question']}{kind}{cond}")
            if q.get("free_text"): print("     (answer in chat)")
            if q.get("dynamic"): print("     (options built from the palette library at ask time)")
            for j, o in enumerate(q.get("options", [])):
                print(f"     {chr(97 + j)}) {o['label']}: {o['description']}")
        print()
    return 0

# ---------------------------------------------------------------- ask
def cmd_ask(a):
    d = load(); Q = d["questions"]
    r = next((x for x in d["rounds"] if x["id"] == a.round), None)
    if not r: print(f"unknown round {a.round}; rounds: {[x['id'] for x in d['rounds']]}"); return 1
    answers = normalise_answers(json.loads(a.answers) if a.answers else {}, Q)
    payload, chat, dynamic, skipped, ids = [], [], [], [], []
    for qid in r["questions"]:
        q = Q[qid]
        if not condition_met(q, answers): skipped.append(qid); continue
        if q.get("free_text"): chat.append(q["question"]); continue
        if q.get("dynamic"): dynamic.append({"id": qid, "header": q["header"], "question": q["question"], **q["dynamic"]}); continue
        ids.append(qid)
        payload.append({"question": q["question"], "header": q["header"], "multiSelect": bool(q.get("multiSelect")),
                        "options": [{k: v for k, v in o.items() if k in ("label", "description", "preview")} for o in q["options"]]})
    out = {"round": r["id"], "title": r["title"]}
    if payload:
        out["AskUserQuestion"] = {"questions": payload}
        out["question_ids"] = ids
    if dynamic: out["build_then_ask"] = dynamic
    if chat: out["ask_in_chat"] = chat
    if skipped: out["skipped_conditions_not_met"] = skipped
    if not (payload or dynamic or chat): out["note"] = "nothing to ask in this round for these answers; go to the next round"
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0

def cmd_rounds(a):
    d = load(); print(" ".join(d["modes"][a.mode]["rounds"])); return 0

def main():
    if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("validate"); p.set_defaults(fn=cmd_validate)
    p = sp.add_parser("show"); p.add_argument("--mode", default="standard", choices=["quick", "standard", "deep"]); p.set_defaults(fn=cmd_show)
    p = sp.add_parser("ask"); p.add_argument("round"); p.add_argument("--answers"); p.set_defaults(fn=cmd_ask)
    p = sp.add_parser("rounds"); p.add_argument("--mode", default="standard", choices=["quick", "standard", "deep"]); p.set_defaults(fn=cmd_rounds)
    a = ap.parse_args()
    sys.exit(a.fn(a))

if __name__ == "__main__":
    main()
