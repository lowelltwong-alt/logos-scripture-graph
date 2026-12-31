"""The repair pack: every sentence of the joined rows that the fix list names, once, with its faults and, for each verse whose sign is
misplaced, all signed words of that verse. usage: repair_pack.py SP ROWS.jsonl FIXES.jsonl OUT.jsonl"""
import json, re, sys
from pathlib import Path
SP = Path(sys.argv[1]); rows = {r["decision_id"]: r for r in map(json.loads, open(sys.argv[2], encoding="utf-8"))}; fx = [json.loads(l) for l in open(sys.argv[3], encoding="utf-8")]; out = sys.argv[4]
src = (SP / "Acts/p0_scripts/check_signs_and_forms_acts.py").read_text(encoding="utf-8").replace("sys.exit(main())", ""); sys.argv = ["k", str(SP)]; K = {"__name__": "k", "__file__": "k"}; exec(compile(src, "k", "exec"), K)
SPLIT = r"(?<=[a-z\])»”’'\"\d][.;])\s+(?=[A-Z«“(\[a-zΑ-Ωα-ω])"
KEY = {"W01-003": r"There too it is prayer", "W02-012": r"G3853", "W03-003": r"7:30", "W05-004": r"G4905", "W05-010": r"G4369", "W09-003": r"G0321", "W09-008": r"G0321", "W09-005": r"G1210", "W10-008": r"G4892", "W12-004": r"sweep for standing", "W12-011": r"G0139"}
def cells(r):
    for k, v in r.items():
        for i, t in enumerate(v if isinstance(v, list) else [v]):
            if isinstance(t, str) and k not in ("attribution", "span", "decision_id", "boundary_label", "provenance", "strong_or_hebrew_tags_used"): yield k, (i if isinstance(v, list) else None), t
P, lost = {}, []
for f in fx:
    r = rows[f["row"]]; hit = None
    for k, i, t in cells(r):
        if f["field"] != "find the sentence" and k != f["field"]: continue
        for s in re.split(SPLIT, t):
            ok = re.search(r"(?<![\d:])%s(?!\d)" % re.escape(f["verse"]), s) and re.search(r"\bsigns?\b|variant|It prints", s) if f["verse"] else re.search(KEY[f["row"]], s)
            if ok: hit = (k, i, s); break
        if hit: break
    if not hit and f["verse"]:                       # the sentence does not use the word "sign": the one that holds the words said
        w = max(re.findall(r"[A-Za-z']{4,}", f["said"]) or [f["said"]], key=len)
        for k, i, t in cells(r):
            for s in re.split(SPLIT, t):
                if k == f["field"] and w in s and re.search(r"(?<![\d:])%s(?!\d)" % re.escape(f["verse"]), s): hit = (k, i, s)
    if not hit: lost.append((f["row"], f["verse"] or f["fault"][:40])); continue
    e = P.setdefault((f["row"],) + hit, {"row": f["row"], "span": r["span"], "field": hit[0], "index": hit[1], "sentence": hit[2], "faults": [], "signs": {}})
    e["faults"].append({"verse": f["verse"], "said": f["said"], "fault": f["fault"]})
    if f["verse"]:
        for c, v in re.findall(r"(?<![\d:.])(\d{1,2})[:.](\d{1,3})", hit[2]):
            g = K["groups"]((int(c), int(v))) if (int(c), int(v)) in K["W"] else []
            if g: e["signs"]["%s:%s" % (c, v)] = [K["around"]((int(c), int(v)), x) for x in g]
B = K["C"].Book(SP / "Acts/lexical/acts_words.v1.jsonl"); show = lambda ps: " ".join("%d:%d" % v for v in ps)
def text(book, ref): return next(l.split("\t", 1)[1] for l in (SP / book).read_text(encoding="utf-8").splitlines() if l.startswith(ref + "\t"))
def evidence(e):
    out = []
    if any(not f["verse"] for f in e["faults"]):
        for g in dict.fromkeys(re.findall(r"\bG\d{4}\b", e["sentence"])): a, b = B.places(g, "rp"), B.places(g, "sbl"); out.append("%s in Acts: RP %d: %s; SBLGNT %d%s" % (g, len(a), show(a), len(b), ": the same" if a == b else ": " + show(b)))
    if e["row"] == "W12-004": out.append("standing (G2476) with the phrase 'in the midst' (G1722 G3319), counted in every form, in both editions: 4:7 (they set others in the midst), 17:22, 27:21. RP 4:7: " + text("Acts/Acts_rp.txt", "Acts.4.7"))
    if e["row"] == "W01-003" and "ASSUMED" in e["sentence"]: out += ["the letter to Rome, chapter 12 verse 12, in the project's RP text of that book: " + text("Rom/Rom_rp.txt", "Rom.12.12") + " (prayer is what is persisted in)", "the letter to Colossae, chapter 4 verse 2: the lexical layer lists the verb G4342 there; the verse itself is not in the project's files, so say nothing about its object"]
    return out
L = [dict(n=i + 1, **e, evidence=evidence(e)) for i, e in enumerate(P.values())]
for e in L:
    if json.dumps(rows[e["row"]], ensure_ascii=False).count(json.dumps(e["sentence"], ensure_ascii=False)[1:-1]) != 1: lost.append((e["row"], "sentence not unique"))
Path(out).write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in L), encoding="utf-8", newline="\n")
print("sentences", len(L), "faults", sum(len(e["faults"]) for e in L), "rows", len({e["row"] for e in L}), "characters", sum(len(json.dumps(e, ensure_ascii=False)) for e in L), "not placed", lost)
