# s04_supp.py -- lane L2 W9: supplementary facts before the deliverable is built. Exact paths only.
import json, re, sys, importlib.util

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W9\work"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rev_lib = importlib.util.module_from_spec(spec); sys.modules["rev_lib"] = rev_lib; spec.loader.exec_module(rev_lib)
skel = getattr(rev_lib, "skeleton", None) or sys.modules["greek_lib"].skeleton
W = rev_lib.load_witnesses()
ORDER = sorted(W["rp"].keys()); POS = {cv: i for i, cv in enumerate(ORDER)}
PART = ORDER[POS[(19, 11)]:POS[(21, 8)] + 1]
def col(cv): return "%d:%d" % cv
def refs(cv): return "Rev.%d.%d" % cv
with open(WORK + "\\W9_rows.jsonl", encoding="utf-8") as f:
    rows = [json.loads(l) for l in f.read().split("\n") if l.strip()]

# 1 validator report
with open(WORK + "\\W9_rows.jsonl.validator_report.json", encoding="utf-8") as f:
    rep = json.load(f)
print("== 1. suite report keys:", list(rep.keys()))
def brief(o, n=230):
    s = json.dumps(o, ensure_ascii=False); return s if len(s) <= n else s[:n] + "...[%d]" % len(s)
for k, v in rep.items():
    if isinstance(v, dict):
        for kk, vv in v.items():
            if kk in ("web_quotes", "universals", "register"):
                print("  %s.%s: %s" % (k, kk, brief(vv, 900)))
    elif isinstance(v, list):
        print("  %s: list %d; first %s" % (k, len(v), brief(v[:2], 500)))
with open(WORK + "\\tool_part.txt", encoding="utf-8") as f:
    tp = f.read()
print("== 2. part validator head:", tp[:1500].replace("\n", " "))
try:
    tj = json.loads(tp)
    print("  part validator keys:", {k: (len(v) if isinstance(v, (list, dict)) else v) for k, v in tj.items()})
except Exception as e:
    print("  (not pure JSON: %s)" % e)

# extract
words = {}; byid = {}; lem = {}
with open(SP + r"\Rev\review\extracts\W9_word_study.v1.jsonl", encoding="utf-8") as f:
    for n, line in enumerate(f, 1):
        if n == 1: continue
        o = json.loads(line)
        if "witness" in o:
            words.setdefault((o["witness"], o["ref"]), []).append(o); byid[o["id"]] = o
        else:
            lem[o["key"]] = o
for k in words: words[k].sort(key=lambda o: o["index"])
def pc(o): return o["parse_code"]["value"]

# 3 POS census
print("== 3. part-of-speech pairs on twins of identical skeleton")
cen = {}; ex = {}
for cv in PART:
    for o in words[("rp", refs(cv))]:
        tw = byid.get((o.get("twin") or {}).get("value"))
        if not tw or skel(o["token"]) != skel(tw["token"]): continue
        a = (o["parse_decoded"]["value"] or {}).get("part_of_speech"); b = (tw["parse_decoded"]["value"] or {}).get("part_of_speech")
        key = "%s|%s" % (a, b); cen[key] = cen.get(key, 0) + 1; ex.setdefault(key, []).append(o["id"])
for k, v in sorted(cen.items(), key=lambda x: -x[1]):
    print("  %4d %s %s" % (v, k, ex[k][:6] if v <= 8 else ""))

# 4 lemma keys
print("== 4. more lemma keys")
LT = [("Rev.19.11", "καλούμενος"), ("Rev.19.11", "καθήμενος"), ("Rev.19.15", "στόματος"), ("Rev.19.18", "σάρκας"), ("Rev.19.17", "ὀρνέοις"),
      ("Rev.19.20", "ψευδοπροφήτης"), ("Rev.20.2", "διάβολος"), ("Rev.20.2", "Σατανᾶς"), ("Rev.20.13", "ἕκαστος"), ("Rev.20.10", "αἰῶνας"),
      ("Rev.19.17", "λέγων"), ("Rev.21.3", "φωνῆς"), ("Rev.21.5", "Γράψον"), ("Rev.20.7", "ὅταν"), ("Rev.21.6", "Γέγονα"), ("Rev.20.6", "Μακάριος"),
      ("Rev.19.20", "ἐπιάσθη")]
def dist(wit, key):
    out = []
    for cv in PART:
        n = sum(1 for o in words[(wit, refs(cv))] if key in o.get("lexeme_keys", []))
        if n: out.append(col(cv) + ("x%d" % n if n > 1 else ""))
    return " ".join(out)
for ref, s in LT:
    for o in words[("rp", ref)]:
        if skel(o["token"]).strip() == skel(s).strip():
            for key in o["lexeme_keys"]:
                L = lem.get(key); tb = (L["lexicon"].get("tbesg") or [{}])[0] if L else {}
                print("  %s idx %d %s %s lemma %s gloss %r AS %s | rp: %s | sbl: %s" % (key, o["index"], o["token"], pc(o), o["lemma"]["value"],
                      (tb.get("columns") or {}).get("gloss"), [e.get("key") for e in (L["lexicon"].get("abbott_smith") or [])] if L else None, dist("rp", key), dist("sbl", key)))
            break
    else:
        print("  NOT FOUND", ref, s)
L = lem.get("G6059")
print("  G6059:", brief(L["headwords"], 200), "| rp:", dist("rp", "G6059"), "| sbl:", dist("sbl", "G6059"), "| sbl contested:", brief(L["book_occurrences"].get("sbl", {}).get("contested"), 200))

# 6 token lists
print("== 6. token lists")
for wit, ref, lo, hi in (("sbl", "Rev.21.6", 0, 6), ("rp", "Rev.21.5", 0, 15), ("rp", "Rev.21.6", 0, 4), ("rp", "Rev.20.13", 20, 28), ("rp", "Rev.20.10", 23, 31),
                         ("rp", "Rev.21.3", 10, 13), ("rp", "Rev.19.17", 12, 15), ("rp", "Rev.20.7", 6, 9), ("rp", "Rev.21.7", 0, 6), ("sbl", "Rev.19.17", 19, 22)):
    print("  %s %s: %s" % (wit, ref, " ".join("%d:%s:%s" % (o["index"], o["token"], pc(o).replace(" ", "_")) for o in words[(wit, ref)][lo:hi])))

# 7 scans
print("== 7. scans")
def strings_of(r):
    for k, v in r.items():
        if isinstance(v, str): yield k, v
        elif isinstance(v, list):
            for x in v:
                if isinstance(x, str): yield k, x
R4 = r"\b(before|after|during|again|then|earlier|later|follows?|preced\w*|subsequent\w*|prior|sequence|next|first|second|finally|meanwhile|returns?|resum\w*)\b"
ctx = {}
for r in rows:
    for k, t in strings_of(r):
        for m in re.finditer(R4, t, flags=re.I):
            c = t[max(0, m.start() - 28):m.end() + 28]
            c = re.sub("[\u0370-\u03FF\u1F00-\u1FFF]+", "G", c)
            ctx.setdefault(m.group(1).lower(), set()).add((r["decision_id"][-1], c))
for w, s in sorted(ctx.items()):
    print("  [%s] %d: %s" % (w, len(s), " || ".join("%s:%s" % x for x in sorted(s)[:7])))
for r in rows:
    for k, t in strings_of(r):
        for m in re.finditer(r"NA28|Nestle|\bNU\b|Textus|\bTR\b|Majority|majuscule|minuscule|papyr|Sinaiticus|Alexandrinus|Vulgate|Septuagint|LXX", t):
            print("  cross-tradition word", r["decision_id"], k, t[max(0, m.start() - 40):m.end() + 40])

# 8 kai eidon heads
k = skel("Καὶ εἶδον").strip()
print("== 8. verses of 19:11-21:8 whose skeleton opens with the kai eidon words: rp %s | sbl %s" % (
    [col(cv) for cv in PART if skel(W["rp"][cv]).strip().startswith(k + " ")], [col(cv) for cv in PART if skel(W["sbl"][cv]).strip().startswith(k + " ")]))
print("   WEB 21:3 holds 'out of heaven':", "out of heaven" in W["web"][(21, 3)], "| WEB 21:3 holds 'throne':", "throne" in W["web"][(21, 3)])
