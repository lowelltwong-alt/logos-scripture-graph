# L2 W10 lane: probe before the build. Validator-report triage summary, compact parse table for the tokens the
# rows' grammar claims rest on, corrected twin comparison, a few strategy lines. Read-only on SP.
import json, re, collections

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W10\work"
P = print

P("=== validator report (private copy)")
rep = json.load(open(WORK + r"\W10_rows.jsonl.validator_report.json", encoding="utf-8"))
def T(x, n=260):
    s = x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "..."
P(" top keys:", list(rep.keys()))
for k, v in rep.items():
    if isinstance(v, dict):
        P(" ", k, "keys:", list(v.keys())[:14])
def walk(v, path, depth=0):
    if isinstance(v, list) and v and depth < 4:
        P("  LIST %s n=%d first=%s" % (path, len(v), T(v[0], 330)))
        if len(v) > 1: P("       second=%s" % T(v[1], 240))
    elif isinstance(v, dict) and depth < 4:
        for k, e in v.items():
            walk(e, path + "." + k, depth + 1)
for name in ("refs_mirror", "universals", "register"):
    for k, v in rep.items():
        if isinstance(v, dict) and name in v:
            walk(v[name], k + "." + name)
tf = rep.get("triage_flags")
P(" triage_flags type:", type(tf).__name__, T(tf, 500))

P("=== compact parse table")
words = {}
with open(SP + r"\Rev\review\extracts\W10_word_study.v1.jsonl", encoding="utf-8") as f:
    first = True
    for line in f:
        if not line.strip(): continue
        o = json.loads(line)
        if first: first = False; continue
        if "id" in o: words[o["id"]] = o
def pc(o): return (o.get("parse_code") or {}).get("value")
def parse(o):
    code = pc(o) or ""; d = dict(person=None, tense=None, voice=None, mood=None, case=None, number=None, gender=None)
    if o["witness"] == "rp":
        seg = code.split("-")
        rest = seg[1:]
        if seg[0] == "V" and rest:
            tvm = rest[0].lstrip("2"); rest = rest[1:]
            if len(tvm) >= 3: d.update(tense=tvm[0], voice=tvm[1], mood=tvm[2])
        for s in rest:
            m = re.match(r"^([123])([SP])$", s)
            if m: d.update(person=m.group(1), number=m.group(2)); break
            m = re.match(r"^([NGDAV])([SP])([MFN])$", s)
            if m: d.update(case=m.group(1), number=m.group(2), gender=m.group(3)); break
            m = re.match(r"^([123])([NGDAV])([SP])$", s)
            if m: d.update(person=m.group(1), case=m.group(2), number=m.group(3)); break
    else:
        c = code[-8:] if len(code) >= 8 else ""
        if len(c) == 8:
            f = lambda ch: None if ch == "-" else ch
            d.update(person=f(c[0]), tense=f(c[1]), voice=f(c[2]), mood=f(c[3]), case=f(c[4]), number=f(c[5]), gender=f(c[6]))
    return d
WANT = {"Rev.21.9": [27, 29], "Rev.21.10": [1, 11, 14], "Rev.21.16": [13], "Rev.21.20": [7], "Rev.21.21": [17], "Rev.22.5": [23], "Rev.22.8": [0, 1, 20],
        "Rev.22.9": [1, 24], "Rev.22.10": [0, 1, 2, 3, 4], "Rev.22.11": [2, 7, 13, 18], "Rev.22.12": [1], "Rev.22.14": [2, 10, 19], "Rev.22.16": [0, 1, 2, 6, 7],
        "Rev.22.17": [2, 5, 6, 7, 11, 12, 16, 19], "Rev.22.18": [0, 1, 4, 12, 14], "Rev.22.19": [1, 3], "Rev.22.20": list(range(12)), "Rev.22.21": list(range(11))}
for ref, idx in WANT.items():
    for i in idx:
        o = words.get("rp:%s:%d" % (ref, i))
        if not o: P("  MISSING rp:%s:%d" % (ref, i)); continue
        tw = (o.get("twin") or {}).get("value"); t = words.get(tw) if tw else None
        P("  %s %s %s lem=%s keys=%s | %s %s lem=%s" % (o["id"], o["token"], pc(o), (o.get("lemma") or {}).get("value"), o.get("lexeme_keys"), tw, pc(t) if t else None, (t.get("lemma") or {}).get("value") if t else None))
for wid in ("sbl:Rev.21.9:28", "sbl:Rev.21.9:30", "sbl:Rev.22.8:12", "sbl:Rev.22.14:2", "sbl:Rev.22.20:8", "sbl:Rev.22.21:4", "sbl:Rev.22.21:5", "sbl:Rev.22.21:6"):
    o = words.get(wid)
    P("  SBL %s %s %s lem=%s keys=%s twin=%s%s" % (wid, o["token"], pc(o), o["lemma"]["value"], o.get("lexeme_keys"), (o.get("twin") or {}).get("value"), (" contested=%s" % o["contested_keys"]) if o.get("contested_keys") else "") if o else "  SBL %s MISSING" % wid)
P("  raw sbl kyrie:", json.dumps({k: v for k, v in words["sbl:Rev.22.20:9"].items() if k in ("token", "parse_code", "parse_decoded", "lemma", "twin")}, ensure_ascii=False))
P("  raw rp kyrie parse_decoded:", json.dumps(words["rp:Rev.22.20:10"]["parse_decoded"], ensure_ascii=False))
P("  rp rows with UNRESOLVED parse_decoded:", [(o["id"], pc(o)) for o in words.values() if o["witness"] == "rp" and (o.get("parse_decoded") or {}).get("tier") == "UNRESOLVED"])
P("  sbl rows with contested_keys:", [(o["id"], o["contested_keys"]) for o in words.values() if o.get("contested_keys")])
P("  sbl case-V tokens in the part:", [(o["id"], pc(o)) for o in words.values() if o["witness"] == "sbl" and parse(o)["case"] == "V"], "| rp case-V:", [(o["id"], pc(o)) for o in words.values() if o["witness"] == "rp" and parse(o)["case"] == "V"])
P("  --- twin pairs differing in case, number, gender or person (corrected reader)")
for o in sorted((x for x in words.values() if x["witness"] == "rp"), key=lambda x: (tuple(int(n) for n in x["ref"].split(".")[1:]), x["index"])):
    tw = (o.get("twin") or {}).get("value"); t = words.get(tw) if tw else None
    if not t: continue
    a, b = parse(o), parse(t)
    d = [k for k in ("case", "number", "gender", "person") if a[k] and b[k] and a[k] != b[k]]
    if d: P("   DIS %s %s token_equal=%s rp=%s sbl=%s %s" % (d, o["id"], o["token"].strip(",.;\u00b7") == t["token"].strip(",.;\u00b7\u2e00\u2e02\u2e03"), pc(o), pc(t), tw))

P("=== strategy lines")
sec = ""
for i, l in enumerate(open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read().split("\n"), 1):
    if l.startswith("## "): sec = l[:40]
    if re.search(r"guide|22:5/22:6|22:9/22:10|one-verse|22:14\b|22:6-22:7|P36|P37|P38", l):
        P("  L%d [%s] %s" % (i, sec, T(l, 520)))
