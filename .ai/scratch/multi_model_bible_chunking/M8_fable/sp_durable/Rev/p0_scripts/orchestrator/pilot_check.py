"""pilot_check.py LENS.json PART: the boss R3B's pilot points c and d on one Greek lens (L2 or L2O), read-only.
Prints counts and up to 12 problems; exit 0 only when every point holds. Also used before every PB render (step 9b)."""
import json, re, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
lens, part = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")), sys.argv[2]
rows = {r["decision_id"]: r for r in map(json.loads, (SP / ("Rev/writer_landed/%s/%s_rows.jsonl" % (part, part))).read_text(encoding="utf-8").splitlines())}
ext = [json.loads(l) for l in (SP / ("Rev/review/extracts/%s_word_study.v1.jsonl" % part)).read_text(encoding="utf-8").splitlines()]
words = {r["id"]: r for r in ext if "parse_decoded" in r}; lem = {r["key"]: r for r in ext if r.get("kind")}
EXPECT = {"W1": 0, "W2": 1, "W3": 3, "W4": 1, "W5": 6, "W6": 3, "W7": 1, "W8": 0, "W9": 0, "W10": 3}   # ruling_r3b.json, point d
bad, n = [], {"records": 0, "HOLDS": 0, "CONFLICTS": 0, "UNAVAILABLE": 0, "layer_rows": 0}
def pairs(o):
    if isinstance(o, dict):
        if "tier" in o:
            yield o.get("tier"), o.get("src")
            if o.get("rule") and not o.get("src"): yield o.get("tier"), "rule " + str(o["rule"])   # a rule-derived field (twin) names its rule, not a source
        for v in o.values(): yield from pairs(v)
    elif isinstance(o, list):
        for v in o: yield from pairs(v)
fids = {f["id"] for f in lens["findings"]}
rc = {r["row_id"]: r for r in lens["rows_checked"]}
if set(rc) != set(rows): bad.append("rows_checked ids differ from the rows: %s" % sorted(set(rows) ^ set(rc))[:5])
for rid, r in rc.items():
    if not isinstance(r.get("layer_recheck"), list): bad.append(rid + " has no layer_recheck list"); continue
    if not any(str(c.get("step", "")).strip().startswith("8") for c in r["checks"]): bad.append(rid + " has no step-8 check")
    for x in r["layer_recheck"]:
        n["records"] += 1; c = x["claim"]; v = rows.get(rid, {}).get(c["field"])
        s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
        if c["text"] not in s and c["text"] not in json.dumps(v, ensure_ascii=False): bad.append("%s %s claim text not in the row: %r" % (rid, c["field"], c["text"][:60]))
        for t in x["tokens"]:
            if t not in words: bad.append("%s token %s is not a word row of the extract" % (rid, t))
        if x["verdict"] not in n or x["verdict"] in ("records", "layer_rows"): bad.append("%s verdict %r" % (rid, x["verdict"]))
        else: n[x["verdict"]] += 1
        if x["verdict"] == "CONFLICTS" and x.get("finding_id") not in fids: bad.append("%s CONFLICTS without a finding id in findings" % rid)
        for l in x["layer_rows"]:
            n["layer_rows"] += 1; src = words.get(l["row"]) or lem.get(l["row"])
            m = re.match(r"(rp|sbl):Rev\.(\d+)\.(\d+):\d+ \.\. (rp|sbl):Rev\.(\d+)\.(\d+):\d+", str(l["row"]))
            if src is None and m:   # a verse range instead of ids: accepted only if EVERY word row in it carries the stated tier and src
                w1, c1, v1, w2, c2, v2 = m.groups(); lo, hi = (int(c1), int(v1)), (int(c2), int(v2)); f = str(l["field"]).split(".")[0]
                rs = [r for r in words.values() if r["witness"] in (w1, w2) and lo <= tuple(map(int, r["ref"].split(".")[1:])) <= hi]
                off = [r["id"] for r in rs if r[f].get("tier") != l["tier"] or str(r[f].get("src")) not in str(l["src"])]
                n["ranges_verified"] = n.get("ranges_verified", 0) + (not off)
                if off or not rs: bad.append("%s range %s: %d of %d rows differ" % (rid, l["row"][:40], len(off), len(rs)))
                continue
            if src is None and x["verdict"] == "UNAVAILABLE" and l.get("tier") == "UNAVAILABLE" or src is None and x["verdict"] == "UNAVAILABLE" and "outside" in str(l.get("field")): n["outside_extract"] = n.get("outside_extract", 0) + 1; continue   # disclosed as outside the extract
            if src is None: bad.append("%s layer row %s not in the extract" % (rid, l["row"])); continue
            f = re.split(r"[.\[= (]", str(l.get("field", "")))[0]
            have = set(pairs(src.get(f, src)))
            m = re.fullmatch(r"parse_code = (.+?); parse_decoded = (.+)", str(l.get("field", "")))
            if m:   # a record naming both fields with the decode table as its source: verify both values and accept that source
                have |= set(pairs(src["parse_decoded"])); dv = src["parse_decoded"].get("value") or {}
                norm = lambda s: re.sub(r"[^a-z0-9]+", " ", s.lower()).split()
                allv = set(norm(" ".join(str(v) for v in dv.values() if v))); said = set(norm(m.group(2)))
                if src["parse_code"].get("value") != m.group(1): bad.append("%s %s parse code stated %s, the row has %s" % (rid, l["row"], m.group(1), src["parse_code"].get("value")))
                if dv and not said <= allv: bad.append("%s %s decoded stated %s, the row has %s" % (rid, l["row"], m.group(2), dv))
                if not dv and "not decoded" not in m.group(2): bad.append("%s %s decoded stated %s, the row is undecoded" % (rid, l["row"], m.group(2)))
                if not dv: continue
            if str(l.get("field", "")).startswith("book_occurrences") and l.get("tier") == "MEASURED" and ("MEASURED", None) in have and ("words rows of this book whose lexeme_keys hold the key" in str(l.get("src")) or (part + "_word_study.v1.jsonl") in str(l.get("src"))):
                n["method_text_as_src"] = n.get("method_text_as_src", 0) + 1; continue   # the extract gives no src here, only this method text
            if (l.get("tier"), l.get("src")) not in have and not (l.get("tier") in {t for t, _ in have} and not l.get("src")): bad.append("%s layer row %s.%s tier/src %s/%s not what the row gives %s" % (rid, l["row"], l.get("field"), l.get("tier"), l.get("src"), sorted(map(str, have))[:3]))
for f in lens["findings"]:
    if f["tier"] == "tier" and not f["id"]: bad.append("tier finding without an id")
if "end_review" not in lens: bad.append("no end_review")
# set B NT totals can be too low, even 0 (Hebrews' blind check; MEASURED in all ten extracts 2026-12-14): no lens may rest on one
SB = re.compile(r"nt_occurrences(\.B|\W+B\b)|\bset B\b|SBLGNT (NT |New Testament )?(total|count)s?", re.I)
def strs(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from strs(v, path + "/" + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from strs(v, path + "/%d" % i)
    elif isinstance(o, str): yield path, o
for path, s in strs(lens):
    if SB.search(s): bad.append("SET B COUNT cited at %s: %s" % (path[:60], s[max(0, SB.search(s).start() - 40):SB.search(s).end() + 60]))
for rr in lens["rows_checked"]:
    for x in rr.get("layer_recheck") or []:
        for l in x["layer_rows"]:
            if str(l.get("field", "")).startswith("nt_occurrences") and not str(l["field"]).startswith("nt_occurrences.A"): bad.append("%s cites %s without naming set A" % (rr["row_id"], l["field"]))
er = lens.get("end_review", []); pd = [e for e in er if e.get("rule") == "parse_disagreement"]
toks = {t for e in pd for t in e["tokens"]}
pairs_n = len({frozenset([t, str((words.get(t, {}).get("twin") or {}).get("value"))]) for t in toks})
# the expected pairs by identity: a twin pair whose decoded case, gender or number is given on both sides and differs; extra entries are allowed
want = set()
for r in words.values():
    s = words.get((r.get("twin") or {}).get("value")) if r["witness"] == "rp" else None
    a, b = (r["parse_decoded"].get("value") or {}), ((s or {}).get("parse_decoded") or {}).get("value") or {}
    if s and any(a.get(k) and b.get(k) and str(a[k]).lower() != str(b[k]).lower() for k in ("case", "gender", "number")): want.add((r["id"], s["id"]))
if len(want) != EXPECT[part]: bad.append("computed %d expected pairs, the boss gives %d: %s" % (len(want), EXPECT[part], sorted(want)))
miss = [w for w in sorted(want) if not set(w) & toks]
if len(miss) > (1 if part == "W4" else 0): bad.append("parse pairs not listed: %s" % miss)
print(json.dumps({"lens": Path(sys.argv[1]).name, "rows": len(rc), "counts": n, "findings": lens["summary"], "end_review": {"parse": len(pd), "parse_pairs": pairs_n, "expected_pairs": EXPECT[part], "abbott_smith": len(er) - len(pd)}, "problems": len(bad)}, ensure_ascii=False))
for b in bad[:12]: print("  -", b[:230])
sys.exit(1 if bad else 0)
