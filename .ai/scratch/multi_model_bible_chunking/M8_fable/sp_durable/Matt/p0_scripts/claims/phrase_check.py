"""Every statement that a Greek phrase or a named thing stands at certain verses, only there, or so many times, where no single Strong's number carries it (R55). For each quoted phrase: every verse of
RP and of SBLGNT that has it by letters, and by dictionary words (any form, same order). usage: phrase_check.py SP_MATT ROWS.jsonl OUT.jsonl"""
import collections, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); av = sys.argv; sys.argv = [av[0], av[1]]; sys.path.insert(0, str(Path(__file__).parent)); import edition_check as e, occ_check as o
KT = {n: {v: " " + " ".join(e.key(t)) + " " for v, t in T.items()} for n, T in (("rp", e.RP), ("sbl", e.SB))}; LV = {"rp": collections.defaultdict(list), "sbl": collections.defaultdict(list)}; F2L = collections.defaultdict(collections.Counter)
for w in o.W:
    k, l = "".join(e.key(w["token"])), o.val(w, "lemma") or ""; l = " ".join(e.key(l)) or k; LV[w["witness"]][o.vv(w)].append(l); F2L[k][l] += 1
LT = {n: {v: " " + " ".join(x) + " " for v, x in d.items()} for n, d in LV.items()}
def find(q):
    k = e.key(q); a = {n: [v for v in e.order if " " + " ".join(k) + " " in KT[n].get(v, "")] for n in KT}; l = [F2L[w].most_common(1)[0][0] if F2L.get(w) else w for w in k]
    b = {n: [v for v in e.order if " " + " ".join(l) + " " in LT[n].get(v, "")] for n in LT}; return a, b
CL = re.compile(r"\bonly\b|nowhere|no other|elsewhere|\boccurs?\b|occurrences?|\brecurs?\b|\breturns?\b|\bonce\b|\btwice\b|\btimes\b|first (?:time|use|place)|again (?:at|in)|also (?:at|stands|in)|never|unique|same (?:words|phrase|two words|three words)|repeats?", re.I)
if __name__ == "__main__":
    out = []; c = collections.Counter()
    for r in map(json.loads, filter(None, Path(av[2]).read_text(encoding="utf-8").split("\n"))):
        a, b = [x.replace("Matt.", "").replace(".", ":") for x in r["span"].split("-")]; inside = e.order[e.idx[a]:e.idx[b] + 1]
        for f, s in o.leaves(r):
            if f == "strong_or_hebrew_tags_used": continue
            for t in re.split(r"(?<=[.;])\s+(?=[A-Zα-ωΑ-Ω\"“])", s):
                u = re.sub(r"(?:rp|sbl|web):Matt\.(\d+)\.(\d+)", r"\1:\2", t); u0 = re.sub(r"\((?:REPORTED|INFERRED|UNAVAILABLE)[^)]*\)", "", u)
                if not CL.search(u0) or re.search(r"CC BY", u): continue
                qs = [q for q in re.findall(r"[\"“]([^\"”]*[Ͱ-Ͽἀ-῿][^\"”]*)[\"”]", t)]; said = list(dict.fromkeys(e.refs(" ".join(re.findall(r"\d+:\d+(?:-(?:\d+:)?\d+)?", u0)))))
                if len(set(re.findall(r"\bG\d{4}\b", t))) == 1 and not qs: continue
                only = bool(re.search(r"\bonly\b|nowhere|no other|\bonce\b|unique|\boccurs? at|\btwice\b|\btimes\b|occurrences?", u0)); D = []
                for q in qs:
                    q1 = re.sub("[%s]" % e.SIG, "", q); A, B = find(q1); al = set(A["rp"]) | set(A["sbl"]); bl = set(B["rp"]) | set(B["sbl"]); D.append({"q": q, "letters": {n: v[:14] for n, v in A.items()}, "words": {n: v[:14] for n, v in B.items()}, "n": len(A["rp"])})
                kind = "phrase" if qs else "words only"; c[kind] += 1; why = []
                if qs and said and len(said) <= 14:
                    allv = set().union(*[set(d["letters"]["rp"]) | set(d["letters"]["sbl"]) | set(d["words"]["rp"]) | set(d["words"]["sbl"]) for d in D]); no = [v for v in said if v not in allv and v not in inside]; mo = [v for v in e.order if v in set().union(*[set(d["letters"]["rp"]) for d in D if d["n"] <= 14]) and v not in said and v not in inside]
                    if no: why.append("no quoted phrase at %s" % no)
                    if mo and only: why.append("a quoted phrase also at %s" % mo[:8])
                if why: c["to look at"] += 1
                out.append({"id": r["decision_id"], "field": f, "s": t, "kind": kind, "why": why, "found": D, "said": said})
    Path(av[3]).write_bytes(("\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n").encode("utf-8")); print(dict(c)); seen = set()
    for x in out:
        k = (x["id"], str(x["why"]))
        if x["why"] and k not in seen: seen.add(k); print("-", x["id"][-3:], "; ".join(x["why"])[:150], "||", re.sub(r"\s*\((?:MEASURED|EXTRACTED)[^)]*\)", "", re.sub(r"(rp|sbl|web):Matt\.(\d+)\.(\d+)", r"\1:\2:\3", x["s"]))[:250])
