"""Compare what the hand-written stories say about the two blind readers with the readers' own files: first divisions, unsure places, closeness. Prints each sentence whose claim the records don't bear out, with the facts, for reading by hand.
usage: check_reader_claims.py FINAL_ROWS [--facts ID ...]   (from SP)"""
import json, re, sys
from pathlib import Path
T = Path("Luke/decision_trail/readers"); k = lambda s: tuple(map(int, s.split(":"))); rows = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8") if l.strip()]; E = {r["decision_id"][-3:]: ["%s:%s" % p for p in re.findall(r"\.(\d+)\.(\d+)", r["span"])] for r in rows}
own, uns = {}, {}
for w, ls in (("RS", ("S1", "S2", "S3", "J")), ("RF", ("F1", "F2", "F3"))):
    J = [json.loads(p.read_text(encoding="utf-8")) for l in ls for p in sorted((T / w / l).glob("S[0-9][0-9].json"))]; own[w] = {s.split("/")[1] for j in J for s in j["seams"]}; uns[w] = {(u if isinstance(u, str) else u["seam"]).split("/")[-1] for j in J for u in j.get("unsure", [])}
V = {w: {x["decision_id"][-3:]: x for x in json.load(open(T / w / ("review_%s.json" % w), encoding="utf-8"))["rows"]} for w in own}; V["RS"]["149"], V["RF"]["149"] = V["RS"]["123"], V["RF"]["123"]
order = [r["decision_id"][-3:] for r in sorted(rows, key=lambda r: r["chunk_index_in_book"])]; nxt = {a: E[b][0] for a, b in zip(order, order[1:])}; D = {}
for p in sorted(Path(__file__).parent.glob("b0[1-8].json")): D.update(json.loads(p.read_text(encoding="utf-8")))
bad = 0
for i, e in D.items():
    f, b = E[i][0], nxt.get(i); near = lambda w: {u for u in uns[w] if k(E[i][0]) <= k(u) <= (k(b) if b else (99, 9))}; fr = {w: f in own[w] for w in own}; bk = {w: b in own[w] or b is None for w in own}; cl = {w: V[w][i]["closeness"] for w in own}
    facts = "front %s %s | back %s %s | unsure RS %s RF %s | %s/%s | first RS %s RF %s" % (f, [w for w in fr if fr[w]], b, [w for w in bk if bk[w]], sorted(near("RS"), key=k), sorted(near("RF"), key=k), cl["RS"], cl["RF"], V["RS"][i]["my_reading_first"][5:], V["RF"][i]["my_reading_first"][5:])
    if "--facts" in sys.argv:
        if i in sys.argv: print(i, facts)
        continue
    for s in re.split(r"(?<=[.?!])\s+", e["story"]):
        P = []; two = re.search(r"\b[Bb]oth (?:blind )?readers\b", s); no = re.search(r"\b[Nn]either (?:blind )?(?:reader|of them|had)\b|no reader had drawn", s, re.I); who = [w for w, n in (("RS", "Sonnet reader"), ("RF", "Fable reader")) if n in s] or (["RS", "RF"] if two else [])
        if no and re.search(r"dr[ae]wn?|chosen", s) and not any(not fr["RS"] and not fr["RF"] and x == f or b and b not in own["RS"] | own["RF"] and x == b for x in (f, b)): P.append("neither drew?")
        if re.search(r"very close", s) and not no:
            for w in who if not ("one" in s.split() or re.search(r"reader (?:very narrowly|as very)", s)) else []:
                if cl[w] != "very close": P.append("%s says %s" % (w, cl[w]))
        if re.search(r"\bcalled (?:the passage|it|the edges|our line) clear", s):
            for w in who:
                if cl[w] != "clear": P.append("%s says %s" % (w, cl[w]))
        if re.search(r"\b(?:called|call) (?:the passage|it) close\b", s):
            for w in who:
                if cl[w] != "close": P.append("%s says %s" % (w, cl[w]))
        if re.search(r"unsure", s):
            for w in who:
                if not near(w): P.append("%s has nothing unsure here" % w)
        if re.search(r"had drawn (?:both|all|the outer) ?(?:edges|lines)|had drawn them|drawn both", s):
            for w in who:
                if not (fr[w] and bk[w]): P.append("%s did not draw both" % w)
        elif re.search(r"had (?:already )?drawn|drew the (?:same )?line|had drawn it", s) and who and not no and not re.search(r"another|a line inside|at 21:12", s):
            for w in who:
                if not (fr[w] or bk[w]): P.append("%s drew neither edge" % w)
        if re.search(r"\bfirst (?:read|had|took|ran|divided|ended|kept|joined|made|cut)|at first|had (?:joined|kept)|had read", s) and who:
            for w in who:
                if fr[w] and bk[w]: P.append("%s drew both edges at first" % w)
        if P: bad += 1; print(i, sorted(set(P)), "\n   ", s, "\n   ", facts)
print("sentences to read:", bad)
