"""Every sentence in the rows that says the two Greek editions differ, or agree, against the two texts. Classes:
  signs   a list of SBLGNT sign verses: compared with the verses that carry a sign
  differ  quotes RP words and SBLGNT words: each must stand in its own text, and must NOT stand in the other (accents, case, signs off)
  both    says both editions have something and quotes Greek: each quotation must stand in both texts
  words   no Greek to test by script: listed for reading
usage: editions.py ROWS.jsonl OUT.json"""
import collections, json, re, sys, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); sys.path.insert(0, "Mark/tools"); import mark_lib  # noqa: E402
W = mark_lib.load_witnesses(); web = sorted(W["web"]); SG = "[⸀⸁⸂⸃⸄⸅⟦⟧]"; cv = lambda r: tuple(int(x) for x in re.split(r"[.:]", r)[-2:])  # noqa: E731
sk = lambda s: re.sub(r"\s+", " ", "".join(c for c in unicodedata.normalize("NFD", re.sub(SG, "", s).lower().replace("ς", "σ")) if (c.isalpha() and c != "ʼ") or c.isspace())).strip()  # noqa: E731
T = {k: {v: " %s " % sk(W[k][v]) for v in W[k]} for k in ("rp", "sbl")}; sign = {v for v in W["sbl"] if re.search(SG, W["sbl"][v])}
R = [json.loads(x) for x in open(sys.argv[1], encoding="utf-8") if x.strip()]; GK = r"[Ͱ-Ͽἀ-῿]"
def leaves(v, p):
    if isinstance(v, str): yield p, v
    elif isinstance(v, list):
        for i, x in enumerate(v): yield from leaves(x, "%s[%d]" % (p, i))
CUE = r"SBLGNT|both (Greek )?(editions|witnesses|texts)|either (edition|witness)|two (editions|witnesses)|\(sbl:|witnesses|alike"
out = []; n = collections.Counter()
def where(verses, q): return [k for k in ("rp", "sbl") if any(" %s " % sk(q) in " ".join(T[k].get(x, "") for x in verses[i:i + 3]).replace("  ", " ") for i in range(len(verses)))]
for r in R:
    a, b = [cv(x) for x in (r["span"].split("-") * 2)[:2]]; sp = [v for v in web if a <= v <= b]
    for f, s in (y for k, v in r.items() if k not in ("strong_or_hebrew_tags_used", "boundary_evidence_refs") for y in leaves(v, k)):
        for q in re.split(r"(?<=[.;])\s+(?=[A-ZΑ-ΩἈ-Ὧ\"0-9])", s):
            if not re.search(CUE, q): continue
            e = {"row": r["decision_id"], "field": f, "sentence": q, "faults": []}; out.append(e); vs = [cv(x) for x in re.findall(r"(?<![\d.:])\d{1,2}:\d{1,3}(?!\d)", q)]
            if re.search(r"(?i)\bsigns?\b", q) and not re.search(GK, q):
                e["class"] = "signs"; L = set(vs)
                for m in re.finditer(r"(\d+):(\d+)(?:-(\d+)| to (\d+):(\d+)| through (\d+):(\d+))", q):
                    c0 = int(m[1]); hi = (c0, int(m[3])) if m[3] else (int(m[4] or m[6]), int(m[5] or m[7])); L |= {v for v in web if (c0, int(m[2])) <= v <= hi}
                L &= set(sp); have = {v for v in sp if v in sign}; neg = re.search(r"(?i)\b(no|without|none|not|free of|clean|lack)", q)
                e["listed"], e["measured"] = sorted(L), sorted(have)
                if neg: e["class"] = "signs, with a negative: read"
                elif L and L != have: e["faults"].append("listed but no sign %s; sign but not listed %s" % (sorted(L - have), sorted(have - L)))
            else:
                Q = [(m.group(3), cv(m.group(4)), (m.group(1) or m.group(2) or "").strip()) for m in re.finditer(r"(?:[\"“]([^\"”]+)[\"”]|((?:" + GK + r"|" + SG + r")(?:[^A-Za-z\"()]*(?:" + GK + r"|" + SG + r"))?[.,;·’ʼ]?))\s*\((rp|sbl):Mark\.(\d+\.\d+)", q)]
                for k, v, w in Q:
                    if re.search(GK, w) and " %s " % sk(w) not in T[k].get(v, "") and " %s " % sk(w) not in (T[k].get(v, "") + T[k].get((v[0], v[1] + 1), "")).replace("  ", " "): e["faults"].append("%s %d:%d does not have %s" % (k, *v, w))
                rp, sb = [(v, w) for k, v, w in Q if k == "rp"], [(v, w) for k, v, w in Q if k == "sbl"]
                same = [(v, w, x) for v, w in rp for y, x in sb if v == y]; both = re.search(r"(?i)\b(in |both |either |the two )(Greek )?(both |two )?(editions?|witnesses|witness|texts)\b|RP and (in )?SBLGNT( alike)?\b|witnesses alike", q) and not re.search(r"(?i)differ|where RP|for RP|RP has|RP reads|SBLGNT (reads|has|prints|opens|asks|lacks|omits)", q)
                if same and not both and [1 for v, w, x in same if sk(w) != sk(x)]:
                    e["class"] = "differ"
                    for v, w, x in same:
                        inS, inR = " %s " % sk(w) in T["sbl"].get(v, ""), " %s " % sk(x) in T["rp"].get(v, "")
                        if inS or inR: e["faults"].append("%d:%d %s" % (*v, "; ".join(z for z in ("RP's words %s stand in SBLGNT too" % w if inS else "", "SBLGNT's words %s stand in RP too" % x if inR else "") if z)))
                elif both and re.search(GK, q):
                    e["class"] = "both"
                    tag = {sk(w): k for k, _, w in Q}
                    for w in set(re.findall(r"(?:" + GK + r"[^A-Za-z\"“”()\[\]]*)+", q)):
                        w = w.strip(" ,.;·"); k = where(sorted(set(vs) | {v for _, v, _ in Q}) or sp, w) or where(sp, w)
                        if len(sk(w)) > 1 and len(k) < 2 and not ({"rp", "sbl"} <= {x for _, x in ((a, b) for a, b in [(y, z) for z, _, y in Q])}): e["faults"].append("%s stands in %s only" % (w, k or "neither"))
                elif same: e["class"] = "same words in both: read"
                elif sb or re.search(GK, q): e["class"] = "one edition quoted"
                else: e["class"] = "words"
            n[e["class"]] += 1; n[e["class"] + " FLAGGED"] += bool(e["faults"])
Path(sys.argv[2]).write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n"); print(len(out), {k: v for k, v in sorted(n.items()) if v})
