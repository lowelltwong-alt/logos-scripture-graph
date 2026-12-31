"""Apply one fix lane's answers (Acts, the one fix pass of OW-40) to the rows, and nothing else.
Every pack item (n) must be covered by exactly one answer, through the answer's "ns" list. An answer is one of:
  {"ns": [..], "way": "LEAVE", "why": "..."}                                      the items stand as written, with the reason
  {"ns": [..], "way": "FIX", "row", "field", "old", "new", "why", ["tier_why"]}   one string replaced in one field; "ns": [] only with "follows": n,
                                                                                    for a further change a SPAN or POINT item needs in the same row
  {"ns": [..], "way": "SPAN", "spans": {"M8-Acts-027": "...", "M8-Acts-028": "..."}, "why"}   only for the two SPAN items
SIGN_NEAR items also carry "kind_found" in their answer: ON_SIGNED_WORD, EDITION_WORD_NOT_SIGNED or OTHER (with the reason in "why").
"field" is a key of the row, or "key[i]" for an item of a list field. For a sentence item "old" is the pack's sentence byte for byte; otherwise
"old" is an exact substring standing once in that field (for unit_type/secondary_unit_type/confidence: the whole value).
Refused unless (as apply_repairs_acts.py, plus): one line; every verse the old text names is kept; tier marks kept or "tier_why"; every «...»
run stands in the old text or in RP or SBLGNT at a verse the new text names (or in the row's span when it names none); a quotation that
opens a paired sign holds its closing sign; no Greek outside «»; every Strong's number new to the text stands in the word layer at a verse the
new text names (or in the row's span); not longer than twice the old plus 160 characters; a SPAN keeps 6:8-7:8 whole, with 027 ending at 6:15
and 028 starting at 7:1; enum fields take only values found in the rows. Every other field of every row is compared with the original.
usage: apply_fix_acts.py --sp SP --rows ROWS.jsonl --pack PACK.jsonl --answers ANSWERS.jsonl --out OUT.jsonl"""
import argparse, collections, hashlib, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ap = argparse.ArgumentParser(); [ap.add_argument(x, required=True) for x in ("--sp", "--rows", "--pack", "--answers", "--out")]; a = ap.parse_args()
raw = Path(a.rows).read_bytes().decode("utf-8"); lines = raw.splitlines(); rows = [json.loads(l) for l in lines]; at = {r["decision_id"]: i for i, r in enumerate(rows)}
pack = {e["n"]: e for e in map(json.loads, Path(a.pack).read_text(encoding="utf-8").splitlines())}
ans = [json.loads(l) for l in Path(a.answers).read_text(encoding="utf-8").splitlines() if l.strip()]
SP = Path(a.sp); T = {w: dict(l.split("\t", 1) for l in (SP / ("Acts/Acts_%s.txt" % w)).read_text(encoding="utf-8").splitlines() if "\t" in l) for w in ("rp", "sbl")}
LAY = collections.defaultdict(set)
for l in open(SP / "Acts/lexical/acts_words.v1.jsonl", encoding="utf-8"):
    w = json.loads(l); c, v = w["ref"].split(".")[1:3]
    for g in (w.get("strongs") or {}).get("value") or []: LAY[(c, v)].add(re.sub(r"^G0*", "G", g))
V = r"(?<![\d:.])(\d{1,2})[:.](\d{1,3})(?!\d)"; vs = lambda s: set(re.findall(V, s)); tiers = lambda s: collections.Counter(re.findall(r"\[([A-Z]+)", s))  # noqa: E731
gnum = lambda s: {re.sub(r"^G0*", "G", g) for g in re.findall(r"\bG\d{1,5}\b", s)}  # noqa: E731
ENUM = {k: {r.get(k) for r in rows} for k in ("unit_type", "secondary_unit_type", "confidence")}
def span_vs(r):
    m = re.match(r"Acts\.(\d+)\.(\d+)-Acts\.(\d+)\.(\d+)$", r["span"]); a1, b1, a2, b2 = (int(x) for x in m.groups())
    return [(str(c), str(v)) for (c, v) in LAY if (a1, b1) <= (int(c), int(v)) <= (a2, b2)]
bad = []; cover = collections.Counter(n for x in ans for n in x.get("ns", []))
bad += ["item %s is covered %d times" % (n, cover[n]) for n in pack if cover[n] != 1] + ["no pack item %s" % n for n in cover if n not in pack]
for x in ans:
    for n in x.get("ns", []):
        if n in pack and pack[n]["kind"] == "SIGN_NEAR" and x.get("kind_found") not in ("ON_SIGNED_WORD", "EDITION_WORD_NOT_SIGNED", "OTHER"): bad.append("item %s: SIGN_NEAR needs kind_found" % n)
        if n in pack and pack[n]["kind"] == "SPAN" and x.get("way") not in ("SPAN", "LEAVE"): bad.append("item %s: a SPAN item takes SPAN or LEAVE" % n)
new = [json.loads(l) for l in lines]; touched = set(); spanrows = {e["row"] for e in pack.values() if e["kind"] in ("SPAN", "POINT")}
def cellref(row, f):
    m = re.match(r"^(\w+)\[(\d+)\]$", f)
    return (row[m[1]], int(m[2])) if m else (row, f)
for x in ans:
    way, ns = x.get("way"), x.get("ns", []); say = lambda m: bad.append("answer %s: %s" % (ns or "follows %s" % x.get("follows"), m))  # noqa: E731
    if way == "LEAVE":
        if not x.get("why"): say("LEAVE without why")
        continue
    if way == "SPAN":
        sp = x.get("spans") or {}
        if set(sp) != {"M8-Acts-027", "M8-Acts-028"} or sp.get("M8-Acts-027") != "Acts.6.8-Acts.6.15" or sp.get("M8-Acts-028") != "Acts.7.1-Acts.7.8": say("the spans must be 027 Acts.6.8-Acts.6.15 and 028 Acts.7.1-Acts.7.8"); continue
        for rid, s in sp.items(): new[at[rid]]["span"] = s; touched.add((rid, "span"))
        continue
    if way != "FIX": say("way must be LEAVE, FIX or SPAN"); continue
    rid, f, o, w = x.get("row"), x.get("field"), x.get("old"), x.get("new")
    if not ns and (x.get("follows") not in pack or rid not in spanrows): say("a follow-on change must name a SPAN or POINT item and its row"); continue
    if rid not in at: say("no row %s" % rid); continue
    for n in ns:
        e = pack.get(n)
        if e and e["row"] != rid: say("item %s belongs to %s" % (n, e["row"]))
        if e and e.get("sentence") and o != e["sentence"]: say("old is not item %s's sentence" % n)
    if not isinstance(w, str) or "\n" in w or w == o or not isinstance(o, str) or not o: say("old or new is missing, has a line break, or new is the same"); continue
    c, k = cellref(new[at[rid]], f.split("[")[0] if f in ENUM else f)
    try: cell = c[k]
    except (KeyError, IndexError, TypeError): say("no field %s" % f); continue
    if f in ENUM:
        if o != cell or w not in ENUM[f]: say("%s: old must be the whole value and new a value found in the rows" % f); continue
        c[k] = w; touched.add((rid, f)); continue
    if cell.count(o) != 1: say("old stands %d times in %s" % (cell.count(o), f)); continue
    if vs(o) - vs(w): say("loses the verses %s" % sorted("%s:%s" % v for v in vs(o) - vs(w)))
    if tiers(o) != tiers(w) and not x.get("tier_why"): say("tier marks changed without tier_why")
    if re.search(r"\[[A-Z]+\]", o) and not re.search(r"\[[A-Z]+\]", w): say("has no tier mark")
    near = vs(w) or set(span_vs(new[at[rid]]))
    for g in re.findall(r"«([^»]*)»", w):
        if g not in o and not any(g in T[t].get("Acts.%s.%s" % v, "") for t in T for v in near): say("Greek not in the old text nor in a verse it names: %s" % g[:40])
        if ("⸂" in g and "⸃" not in g) or ("⸄" in g and "⸅" not in g): say("a quotation opens a paired sign without its close: %s" % g[:40])
    if re.search(r"[\u0370-\u03ff\u1f00-\u1fff]", re.sub(r"«[^»]*»", "", w)) and not re.search(r"[\u0370-\u03ff\u1f00-\u1fff]", re.sub(r"«[^»]*»", "", o)): say("Greek outside quotation marks")
    for g in gnum(w) - gnum(o):
        if not any(g in LAY[v] for v in near): say("%s does not stand in the layer at %s" % (g, sorted("%s:%s" % v for v in near)[:4]))
    if len(w) > 2 * len(o) + 160: say("too long")
    c[k] = cell.replace(o, w); touched.add((rid, f.split("[")[0]))
if bad: print("REFUSED"); print("\n".join(bad[:60])); sys.exit(1)
other = [(o["decision_id"], k) for o, m in zip(rows, new) for k in set(o) | set(m) if o.get(k) != m.get(k) and (o["decision_id"], k) not in touched]
if other or [list(r) for r in rows] != [list(r) for r in new]: print("REFUSED: other fields changed: %s" % other[:5]); sys.exit(1)
F = [lambda o: json.dumps(o, ensure_ascii=False), lambda o: json.dumps(o, ensure_ascii=True), lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))]
out = []
for l, o, m in zip(lines, rows, new):
    f = next((f for f in F if f(o) == l), None)
    if f is None: print("REFUSED: a row is in no known form"); sys.exit(1)
    out.append(l if o == m else f(m))
data = ("\n".join(out) + "\n").encode("utf-8")
with open(a.out, "xb") as fh: fh.write(data)
print(json.dumps({"verdict": "APPLIED", "answers": len(ans), "items": len(pack), "ways": dict(collections.Counter(x.get("way") for x in ans)), "rows_changed": sum(x != y for x, y in zip(lines, out)), "rows": len(out), "rows_before_sha256": hashlib.sha256(raw.encode("utf-8")).hexdigest(), "rows_after_sha256": hashlib.sha256(data).hexdigest(), "other_fields_changed": 0}))
