"""R55, third pass. (a) Every sentence that says ONLY, NOWHERE ELSE, ONCE, 'N places' or 'one occurrence': the quoted phrase by dictionary words in BOTH editions against the verses it names. (b) Every Strong's number followed
by a verse list, in any sentence: is the word at each verse, and does a stated total fit. usage: only_check.py SP_MATT ROWS.jsonl OUT.jsonl"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); av = sys.argv; sys.argv = av[:2]; sys.path.insert(0, str(Path(__file__).parent)); import edition_check as e, occ_check as o, phrase_check as p
ONLY = re.compile(r"\bonly\b|nowhere|no other|\bonce\b|\btwice\b|unique|one occurrence|\bnever\b|two places|\d+ places|both (?:places|times)|\b(?:two|three|four|five|six|seven) (?:places|times|verses)", re.I); out = []; n = m = 0
srt = lambda S: sorted(S, key=lambda v: e.idx[v])
for r in map(json.loads, filter(None, Path(av[2]).read_text(encoding="utf-8").split("\n"))):
    a, b = [x.replace("Matt.", "").replace(".", ":") for x in r["span"].split("-")]; inside = set(e.order[e.idx[a]:e.idx[b] + 1])
    for f, s in o.leaves(r):
        if f == "strong_or_hebrew_tags_used": continue
        for t in re.split(r"(?<=[.;])\s+(?=[A-Zα-ωΑ-Ω\"“])", s):
            u = re.sub(r"\((?:REPORTED|INFERRED|UNAVAILABLE|MEASURED|EXTRACTED)[^)]*\)", "", re.sub(r"(?:rp|sbl|web):Matt\.(\d+)\.(\d+)", r"\1:\2", t)); said = set(e.refs(" ".join(re.findall(r"\d+:\d+(?:-(?:\d+:)?\d+)?", u))))
            if ONLY.search(u) and "CC BY" not in t:
                n += 1
                for q in dict.fromkeys(re.findall(r"[\"“]([^\"”]*[Ͱ-Ͽἀ-῿][^\"”]*)[\"”]", t)):
                    q1 = re.sub("[%s]" % e.SIG, "", q); k = e.key(q1); best = set(); A, B = p.find(q1); best = set(A["rp"]) | set(A["sbl"]) | set(B["rp"]) | set(B["sbl"])
                    if len(k) > 2 and re.match(r"(?:εισ|εν|εκ|επι|προσ|απο|δια|και|τοτε)$", k[0]): A, B = p.find(" ".join(k[1:])); best |= set(A["rp"]) | set(A["sbl"]) | set(B["rp"]) | set(B["sbl"])
                    mo = best - said - inside
                    if mo and len(best) <= 30 and len(k) > 1 or mo and len(k) == 1 and len(best) <= 12: out.append({"id": r["decision_id"], "field": f, "kind": "phrase", "q": q, "also": srt(mo), "at": srt(best), "s": t})
            seg = re.split(r"(?=\bG\d{1,4}\b)", u)
            for i, x in enumerate(seg[1:], 1):
                g = "G%04d" % int(re.match(r"G(\d+)", x).group(1)); R = set(o.occ["rp"][g]) | set(o.sblv(g)) | set(o.occ["sbl"][g]); y = re.split(r";|, and (?=[a-z]+ing\b|the )|, while|, but|, so|, which", x)[0]; vs = e.refs(" ".join(re.findall(r"\d+:\d+(?:, \d+(?![:\d]))*", re.sub(r"\d+:\d+-(?:\d+:)?\d+", "", y)))); m += bool(vs)
                no = [v for v in vs if v not in R]
                if no and R: out.append({"id": r["decision_id"], "field": f, "kind": "number", "q": g, "also": no, "at": srt(R)[:14], "s": t})
Path(av[3]).write_bytes(("\n".join(json.dumps(x, ensure_ascii=False) for x in out) + "\n").encode("utf-8")); print("only-type sentences", n, "number lists", m, "to look at", len(out)); seen = set()
for x in out:
    k = (x["id"], x["q"])
    if k not in seen: seen.add(k); print("-", x["id"][-3:], x["kind"], x["q"][:44], "|", x["also"][:9], "||", re.sub(r"\s*\((?:MEASURED|EXTRACTED)[^)]*\)", "", re.sub(r"(rp|sbl|web):Matt\.(\d+)\.(\d+)", r"\1:\2:\3", x["s"]))[:260])
