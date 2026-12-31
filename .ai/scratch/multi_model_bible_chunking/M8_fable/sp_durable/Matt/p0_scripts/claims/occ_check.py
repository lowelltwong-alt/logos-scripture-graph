"""Every statement in the rows that a Strong's number stands at certain verses, only there, or so many times (R55). RP is counted by the layer's numbers; SBLGNT by its own dictionary word (the words the
layer pairs with that number), never by the layer's link alone. Prints what does not fit; nothing is changed. usage: occ_check.py SP_MATT ROWS.jsonl OUT.jsonl LIMIT"""
import collections, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); av = sys.argv; sys.argv = [av[0], av[1]]; sys.path.insert(0, str(Path(__file__).parent)); import edition_check as e
W = [json.loads(l) for l in (Path(av[1]) / "lexical/matt_words.v1.jsonl").open(encoding="utf-8")]; val = lambda w, k: (w.get(k) or {}).get("value")
occ = {"rp": collections.defaultdict(list), "sbl": collections.defaultdict(list)}; by = {w["id"]: w for w in W}; lem = collections.defaultdict(set); L2 = collections.defaultdict(list); vv = lambda w: w["ref"][5:].replace(".", ":")
for w in W:
    for g in val(w, "strongs") or []: occ[w["witness"]][g].append(vv(w))
    if w["witness"] == "sbl" and val(w, "lemma"): L2[val(w, "lemma")].append(vv(w))
for w in W:
    t = by.get(val(w, "twin")) if w["witness"] == "rp" else None
    for g in (val(w, "strongs") or []) if t else []:
        if val(t, "lemma"): lem[(g)].add(val(t, "lemma"))
sblv = lambda g: [x for l in lem[g] for x in L2[l]]
NUM = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty".split())}; NUM.update({"once": 1, "twice": 2, "thrice": 3})
N = r"(\d+|%s)" % "|".join(NUM); num = lambda s: int(s) if s.isdigit() else NUM[s.lower()]
def leaves(x, p=""):
    if isinstance(x, str): yield p, x
    elif isinstance(x, dict):
        for k, v in x.items(): yield from leaves(v, p + "." + k if p else k)
    elif isinstance(x, list):
        for v in x: yield from leaves(v, p)
if __name__ == "__main__":
    c = collections.Counter(); out = []
    for r in map(json.loads, filter(None, Path(av[2]).read_text(encoding="utf-8").split("\n"))):
        a, b = [x.replace("Matt.", "").replace(".", ":") for x in r["span"].split("-")]; inside = set(e.order[e.idx[a]:e.idx[b] + 1])
        for f, s in leaves(r):
            for t in re.split(r"(?<=[.;])\s+(?=[A-Zα-ωΑ-Ω\"“])", s):
                gs = list(dict.fromkeys(re.findall(r"\bG\d{4}\b", t)))
                if len(gs) != 1:
                    if len(gs) > 1 and re.search(r"only|times|occurr|counts?\b", t) and f != "strong_or_hebrew_tags_used": c["several numbers, for a person"] += 1; out.append({"id": r["decision_id"], "field": f, "s": t, "kind": "several"})
                    continue
                g = gs[0]; u = re.sub(r"\((?:MEASURED|EXTRACTED|REPORTED|INFERRED)[^)]*\)", "", re.sub(r"(?:rp|sbl|web):Matt\.(\d+)\.(\d+)", r"\1:\2", t)); u2 = re.sub(r"\d+:\d+(?:-(?:\d+:)?\d+)?", "@", u); rv, sv = occ["rp"][g], sblv(g); RV, SV = set(rv), set(sv)
                said = list(dict.fromkeys(e.refs(" ".join(re.findall(r"\d+:\d+(?:-(?:\d+:)?\d+)?(?:, \d+(?!:|\d))*", u))))); bad = []
                nums = [num(m.group(1)) for m in re.finditer(N + r" (?:\w+ ){0,2}?(?:occurrences?|times|places?|verses|uses|instances)\b", u2, re.I)] + [num(m) for m in re.findall(r"\b(once|twice)\b", u2)] + [num(m) for m in re.findall(r"(?:occurs|stands|counts it|used|found|named|uses it) (?:at )?" + N + r"\b", u2)]
                listy = re.search(r"\boccurs?\b|occurrences?|stands? (?:at|in|only)|\bonly\b|recurs?|counts?\b|\btimes\b|places|elsewhere|nowhere|once|twice", u)
                if not listy and not nums: continue
                c["statements tested"] += 1; good = {len(rv), len(RV), len(sv), len(SV), len(said), len([x for x in rv if x in inside]), len(RV & inside), len([x for x in rv if x in said]), len(rv) - len([x for x in rv if x in said]), len([x for x in sv if x in inside]), len(RV - inside), len(RV) - 1, len(rv) - 1}
                chs = {x.split(":")[0] for x in said} | {a.split(":")[0]}; good |= {len([x for x in rv if x.split(":")[0] == h]) for h in chs}
                for n in nums:
                    if n not in good: bad.append("number %d not found; RP %d words in %d verses, SBL %d in %d" % (n, len(rv), len(RV), len(sv), len(SV)))
                if said and re.search(r"\bonly\b|its (?:\w+ )?(?:occurrences|places|uses)|occurs at|stands at", u) and "-" not in " ".join(re.findall(r"\d+:\d+-\d+", u)):
                    no = [x for x in said if x not in RV | SV and x not in inside]; mo = sorted((RV - set(said)), key=lambda v: e.idx[v]) if re.search(r"\bonly\b|nowhere else|occurs at", u) else []
                    if no: bad.append("not at %s" % no)
                    if mo: bad.append("RP also at %s" % mo[:9])
                if bad: c["does not fit"] += 1; out.append({"id": r["decision_id"], "field": f, "s": t, "kind": "misfit", "g": g, "why": bad})
    Path(av[3]).write_bytes(("\n".join(json.dumps(o, ensure_ascii=False) for o in out) + "\n").encode("utf-8")); print(dict(c)); seen = set(); n = 0
    for o in out:
        k = (o["id"], o.get("g"), str(o.get("why")))
        if o["kind"] == "misfit" and k not in seen and n < int(av[4]): seen.add(k); n += 1; print("-", o["id"][-3:], o["g"], "; ".join(o["why"])[:170], "||", re.sub(r"\((?:MEASURED|EXTRACTED)[^)]*\)", "", o["s"])[:230])
