"""FX2 script-first, by the coordinating session's order of 2026-12-21: each Strong's citation the layer check flagged is compared by script with the word layer at the cited verse.
A citation is decided only when a quoted Greek word stands right beside the number (within 30 characters, no other G-number between) and its verse is known
(the (rp:|sbl:Acts.C.V) tag after the quotation, else the nearest C:V before it in the sentence, else the row's span):
  KEEP     a word of the quotation carries the cited number in the layer at that verse (the flag was a false alarm)
  CORRECT  the quotation is one word, it does not carry the cited number there, and it carries exactly one other number there: that number replaces the cited one
  LANE     everything else (no quoted word beside it, a multi-word quotation without the number, a word with several numbers or none, a scoped count claim)
The layer: lexical/acts_words.v1.jsonl (ref Acts.C.V, witness rp|sbl, token, strongs.value). Forms are compared NFC, lower-case, without punctuation or critical signs.
Writes OUT_ROWS (CORRECT applied; refuses unless the rows are unchanged elsewhere), DECIDED.jsonl (every flagged citation with its way and evidence) and LANE_GNUM.json
(the LANE ones in check_gnumbers.py's shape, for fix_pack_acts.py). Create-only.
usage: decide_gnumbers_acts.py ROWS.jsonl GNUM.json WORDS.jsonl OUT_ROWS.jsonl DECIDED.jsonl LANE_GNUM.json"""
import collections, copy, json, re, sys, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); a = sys.argv
rows = [json.loads(l) for l in Path(a[1]).read_text(encoding="utf-8").split("\n") if l]; R = {r["decision_id"]: r for r in rows}
G = json.loads(Path(a[2]).read_text(encoding="utf-8"))
norm = lambda t: re.sub(r"[^\wʼ]", "", unicodedata.normalize("NFC", t)).lower().replace("ς", "σ")  # noqa: E731
gn = lambda g: re.sub(r"^G0*", "G", g)  # noqa: E731
LAY = collections.defaultdict(set)  # (witness, (c, v), form) -> numbers
for l in open(a[3], encoding="utf-8"):
    w = json.loads(l); c, v = (int(x) for x in w["ref"].split(".")[1:3])
    for g in (w.get("strongs") or {}).get("value") or []: LAY[(w["witness"], (c, v), norm(w["token"]))].add(gn(g))
def span(r):
    m = re.match(r"Acts\.(\d+)\.(\d+)-Acts\.(\d+)\.(\d+)$", r["span"]); a1, b1, a2, b2 = (int(x) for x in m.groups())
    return [(c, v) for (w, (c, v), f) in LAY if w == "rp" and (a1, b1) <= (c, v) <= (a2, b2)]
SPAN = {rid: sorted(set(span(r))) for rid, r in R.items()}
Q = re.compile(r"«([^»]+)»(\s*\((rp|sbl):Acts\.(\d+)\.(\d+)\))?")
def beside(s, g):
    """Quotations within 30 characters of the number g, with no other G-number between; each with its verse tag or the nearest C:V before it."""
    out = []
    for gm in re.finditer(r"\bG0*%s\b" % g[1:], s):
        for qm in Q.finditer(s):
            lo, hi = (qm.end(), gm.start()) if qm.end() <= gm.start() else (gm.end(), qm.start()) if gm.end() <= qm.start() else (None, None)
            if lo is None or hi - lo > 30 or re.search(r"\bG\d+", s[lo:hi]): continue
            if qm[3]: wit, vs = [qm[3]], [(int(qm[4]), int(qm[5]))]
            else:
                cv = list(re.finditer(r"(?<![\d.:])(\d{1,2}):(\d{1,2})(?![\d])", s[:qm.start()])); wit = ["rp", "sbl"]
                vs = [(int(cv[-1][1]), int(cv[-1][2]))] if cv else None
            out.append({"quote": qm[1], "witness": wit, "verses": vs})
    return out
def field_of(r, s):
    hits = []
    for k, v in r.items():
        if isinstance(v, str) and s in v: hits.append((r, k))
        elif isinstance(v, list): hits += [(v, i) for i, x in enumerate(v) if isinstance(x, str) and s in x]
    return hits
VN = collections.defaultdict(set)
for (w, v, f), n in LAY.items(): VN[v] |= n
STOP = set("about after again also among another around before being beside between both came come does done each even every first found from given here into itself just later least made many more most much next once only other over same says said seen since some still such than that their them then there these they this those three told under until upon used uses very what when where which while whom whose with word words verb verbs noun nouns form forms place places time times stands stand book acts sblgnt measured extracted inferred assumed reported transcribed unavailable greek speech scene verse verses line".split())
def words(s): return {w for w in re.findall(r"[a-z]{4,}", re.sub(r"«[^»]*»|\([^)]*\)", " ", s.lower())) if w not in STOP}
GL = collections.defaultdict(set)
with open(Path(a[3]).parent / "acts_lemmas.v1.jsonl", encoding="utf-8") as fh:
    for l in fh:
        k = gn(json.loads(l)["key"])
        for gv in re.findall(r'"gloss":\s*"([^"]*)"', l): GL[k] |= {w for w in re.findall(r"[a-z]{3,}", gv.lower()) if w not in STOP}
def gloss_hits(sw, gw): return {w for w in sw for x in gw if w == x or (min(len(w), len(x)) >= 4 and (w.startswith(x) or x.startswith(w))) or (len(w) >= 6 and len(x) >= 6 and w[:6] == x[:6])}
def m(sw, gw): return bool(gloss_hits(sw, gw))
def acts_verses(s):
    named, other = [], False
    for cm in re.finditer(r"(?<![\d.:])(\d{1,2}):(\d{1,2})(?![\d])", s):
        bk = re.search(r"([1-3]?\s?[A-Z][a-z]+)\s$", s[max(0, cm.start() - 14):cm.start()])
        if bk and bk[1].strip() != "Acts": other = True
        elif (int(cm[1]), int(cm[2])) in VN: named.append((int(cm[1]), int(cm[2])))
    return sorted(set(named)), other
GLOSSFLAG = {(h["row"], h["sentence"], gn(h["g"])) for h in G["gloss_not_near"]}
flagged = [("not at the verses named", h) for h in G["not_at_the_verses"]] + [("no gloss or Greek form near it", h) for h in G["gloss_not_near"]] + [("a scoped count to read", c) for c in G["count_claims"] if c["flag"] is None]
new = copy.deepcopy(rows); NB = {r["decision_id"]: r for r in new}; decided, E, done = [], [], set()
for why, h in flagged:
    for g in ([h["g"]] if "g" in h else h["numbers"]):
        g = gn(g); way, ev = "LANE", {}
        if why != "a scoped count to read":
            qs = beside(h["sentence"], g)
            if len(qs) == 1:
                q = qs[0]; forms = [norm(t) for t in q["quote"].split() if norm(t)]; vs = q["verses"] or SPAN[h["row"]]
                nums = {f: set().union(*[LAY.get((w, v, f), set()) for w in q["witness"] for v in vs]) for f in forms}
                ev = {"quote": q["quote"], "witness": q["witness"], "verses": ["%d:%d" % v for v in vs][:6] + (["…"] if len(vs) > 6 else []), "layer_numbers": {f: sorted(n) for f, n in nums.items()}}
                if any(g in n for n in nums.values()): way = "KEEP"
                elif len(forms) == 1 and len(nums[forms[0]]) == 1: way = "CORRECT"; ev["to"] = next(iter(nums[forms[0]]))
            else: ev = {"quotations_beside": len(qs)}
            if way == "LANE" and len(qs) != 1:
                named, other = acts_verses(h["sentence"]); sw = words(h["sentence"])
                if why == "not at the verses named" and not named and other and g in set().union(*[VN[v] for v in SPAN[h["row"]]]) and (h["row"], h["sentence"], g) not in GLOSSFLAG:
                    way = "KEEP"; ev = {"rule": "the only verses named belong to another book, the number stands in the row's span, and the gloss check passed"}
                elif False:  # the gloss-match correction (a gloss of another number at the one named verse) was tried 2026-12-21 and was wrong 6 of 6 times (it matched Herod, Paul, name, hall, hands, letter); never decide by it
                    pass
        if way == "CORRECT":
            key = (h["row"], h["sentence"], g)
            if key in done: continue
            done.add(key); hit = field_of(NB[h["row"]], h["sentence"])
            if len(hit) != 1: way = "LANE"; ev["why_not_corrected"] = "sentence not found once in the row"
            else:
                c, k = hit[0]; old = c[k]; ns = re.sub(r"\bG0*%s\b" % g[1:], lambda m: ev["to"] if m[0] == g else "G" + ev["to"][1:].zfill(len(m[0]) - 1), h["sentence"], count=0)
                if h["sentence"].count(g) + len(re.findall(r"\bG0+%s\b" % g[1:], h["sentence"])) != 1: way = "LANE"; ev["why_not_corrected"] = "the number stands more than once in the sentence"
                else: c[k] = old.replace(h["sentence"], ns, 1); ev["old_sentence"], ev["new_sentence"] = h["sentence"], ns
        decided.append({"row": h["row"], "flag": why, "number": g, "way": way, "sentence": h["sentence"], **ev})
chk = copy.deepcopy(new); CB = {r["decision_id"]: r for r in chk}
for d in decided:
    if d["way"] == "CORRECT":
        hit = field_of(CB[d["row"]], d["new_sentence"])
        if len(hit) != 1: E.append("cannot undo %s" % d["row"]); continue
        c, k = hit[0]; c[k] = c[k].replace(d["new_sentence"], d["old_sentence"], 1)
if chk != rows: E.append("rows differ outside the corrected numbers")
if E: sys.exit("REFUSED: " + "; ".join(E[:10]))
lane = {"not_at_the_verses": [], "gloss_not_near": [], "count_claims": []}; LK = {(d["row"], d["sentence"], d["number"]) for d in decided if d["way"] == "LANE"}
for why, h in flagged:
    gs = [gn(x) for x in ([h["g"]] if "g" in h else h["numbers"])]
    if any((h["row"], h["sentence"], g) in LK for g in gs): lane[{"not at the verses named": "not_at_the_verses", "no gloss or Greek form near it": "gloss_not_near", "a scoped count to read": "count_claims"}[why]].append(h)
for p, data in ((a[4], "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in new)), (a[5], "".join(json.dumps(d, ensure_ascii=False) + "\n" for d in decided)), (a[6], json.dumps(lane, ensure_ascii=False, indent=1) + "\n")):
    with open(p, "xb") as fh: fh.write(data.encode("utf-8"))
print(json.dumps({"flagged_citations": len(decided), "ways": collections.Counter(d["way"] for d in decided), "by_flag": {f: dict(collections.Counter(d["way"] for d in decided if d["flag"] == f)) for f in sorted({d["flag"] for d in decided})}}, ensure_ascii=False))
for d in [d for d in decided if d["way"] != "LANE"]: print(d["way"], d["row"][-3:], d["number"], d.get("to", ""), d.get("quote", d.get("rule", ""))[:80])
