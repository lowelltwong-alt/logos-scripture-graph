"""Every hand-written sentence that credits a blind reader with a line of its own, tested against the places that reader had been shown. A line at a shown place must be named as shown in the same sentence. usage: check_before.py disputes.json shown_before.json"""
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8"); E = json.load(open(sys.argv[1], encoding="utf-8"))["entries"]; S = json.load(open(sys.argv[2], encoding="utf-8")); SH = S["shown_to_either"]; k = lambda v: tuple(map(int, v.split(":")))  # noqa: E731
R = sorted((json.loads(l) for l in open("Luke/close/rows_final.v5.jsonl", encoding="utf-8") if l.strip()), key=lambda r: r["chunk_index_in_book"]); A = {r["decision_id"]: ":".join(re.search(r"\.(\d+)\.(\d+)", r["span"]).groups()) for r in R}; o = [r["decision_id"] for r in R]; N = {a: A[b] for a, b in zip(o, o[1:])}
CL = re.compile(r"\b(?:drew|drawn|draw|cut|divided|marked|began|ended|put|read|took|had no line|first)\b"); W = re.compile(r"\b[Rr]eaders?\b|\b[Bb]oth\b|\b[Nn]either\b|\b[Tt]hey\b"); OWN = re.compile(r"before (?:it|they|seeing|either|any)[^.]{0,40}(?:ours?|rows?|reasons)|themsel|itself|on (?:its|their) own|unprompted|same (?:line|lines|cut|place)|both (?:lines|edges)|independen|theirs alone|at first|\bfirst\b|had (?:drawn|marked|cut|divided)")
n = bad = tot = 0
for e in E:
    d = e["decision_id"]; edge = [v for v in (A[d], N.get(d)) if v in SH]
    for f in ("reason", "story", "would_change_it", "still_open"):
        for x in re.split(r"(?<=[.?!])\s+", e["ruling"]["reason"] if f == "reason" else e[f]):
            if not (W.search(x) and CL.search(x) and OWN.search(x)): continue
            tot += 1; c, _ = k(A[d]); named = {v for v in re.findall(r"\b\d+:\d+", x)}; r = set()
            for a, b in re.findall(r"\b(\d+:\d+)/(\d+:\d+)", x): named.discard(a); named.add(b)
            for a, b in re.findall(r"\b(\d+:\d+)-(\d+(?::\d+)?)", x): r.add(a)
            hit = [v for v in edge if v in named or re.search(r"both (?:lines|edges)|same (?:line|lines)|themsel", x) and not (named - set(SH))] + [v for v in named if v in SH and v not in edge]
            if hit: n += 1; ok = bool(re.search(r"packet|instructions|joins", x)); bad += not ok; print("ok " if ok else "LOOK", d[-3:], f, sorted(set(hit)), {v: SH[v] for v in set(hit)}, "|", x)
print("sentences that credit a reader with a line", tot, "| touch a shown place", n, "| without saying so", bad)
