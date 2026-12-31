"""The facts of gen_disputes.py --facts as three packets for the story writers, in plain form: no tier labels, no witness prefixes, with the World English Bible at the passage's edges.
usage: mk_trail_packets.py SP FACTS.json OUTDIR SHARES FIRST TOTAL [IDS.json]   (shares FIRST, FIRST+1 ... of TOTAL; IDS.json: only these decisions)"""
import json, re, sys
from pathlib import Path
SP, F, O = Path(sys.argv[1]), json.load(open(sys.argv[2], encoding="utf-8")), Path(sys.argv[3]); N, N0, NT = map(int, sys.argv[4:7]); O.mkdir(); ONLY = set(json.load(open(sys.argv[7], encoding="utf-8"))) if len(sys.argv) > 7 else None
sys.path.insert(0, str(SP / "Matt/tools")); import matt_lib  # noqa: E402
W = matt_lib.load_witnesses()["web"]; V = sorted(W); ix = {v: i for i, v in enumerate(V)}; at = {e["decision_id"][-3:]: "the passage %s" % e["row_now"]["span"] for e in F}
def clean(s):
    s = re.sub(r"\s*\((?:[A-Za-z ,;:]*\b)?(?:EXTRACTED|MEASURED|INFERRED|REPORTED|ASSUMED)\b[^()]*(?:\([^()]*\)[^()]*)*\)", "", str(s)); s = re.sub(r"\b(rp|sbl|web):Matt\.(\d+)\.(\d+)(?:-Matt\.(\d+)\.(\d+))?", lambda m: "%s%s:%s%s" % ({"rp": "", "sbl": "SBLGNT ", "web": "WEB "}[m[1]], m[2], m[3], "-%s:%s" % (m[4], m[5]) if m[4] else ""), s)
    s = re.sub(r"\bMatt\.(\d+)\.(\d+)", r"\1:\2", s).replace("-Matt.", "-"); s = re.sub(r"M8-Matt-(\d{3})", lambda m: at.get(m[1], "another passage"), s); return re.sub(r"\s+([.,;:])", r"\1", " ".join(s.split()))
def web(v): return "WEB %d:%d: %s" % (*v, " ".join(W[v].split())) if v in W else ""
FILE = lambda x: ", ".join(re.sub(r"^Matt/|^.*/(?=confirm_)", "", f) for f in x["file"])  # noqa: E731
HOLD = {"RS": "Sonnet", "RF": "Fable"}
def words(e):  # the facts of one decision by their ids, cleaned; the row's own reason only where it was changed
    b, o = e["before_after"], {}; new = e["moved"] or {"boundary_rationale", "strongest_rejected_alternative"} & set(b["fields_reworded_in_the_fix_pass"])
    a0, b0 = (tuple(map(int, x.split(":"))) for x in (re.findall(r"\d+:\d+", e["row_now"]["span"]) * 2)[:2]); nx = V[ix[b0] + 1] if b0 in ix and ix[b0] + 1 < len(V) else None
    for i, x in e["facts"].items():
        s = clean(x["text"]) if i != "T" else " / ".join(x for x in (web(a0), web(b0) if b0 != a0 else "", web(nx) if nx else "") if x)
        if i == "C2" and "[the first confirm reader" in s:
            cut = " (the rest of the note checks single statements of the row)"; h, _, z = s.partition(". [the first" if ". [the first" in s else ". "); z = ("[the first" if ". [the first" in s else "") + z; s = h + ". " + " || ".join(q if len(q) <= 460 else q[:460].rsplit(" ", 1)[0] + cut for q in z.split(" || "))
        elif i == "C2" and len(s) > 520: s = s[:520].rsplit(" ", 1)[0] + " (the rest of the note checks single statements of the row)"
        if i == "O": s = " || ".join(z[:500] for z in s.split(" || "))
        o[i] = s
    return o
def one(e, X):
    d = e["doubt"]; u = "; ".join("the %s reader at %s" % (HOLD[w], ", ".join(v)) for w, v in d["unsure_at_an_edge"].items() if v)
    o = ["## %s | %s | %s" % (e["decision_id"][-3:], e["row_now"]["span"], e["story_length"]), "", "**Listed because:** " + "; ".join(clean(x) for x in e["listed_because"]) + ".", ""]
    if e["moved"]: b = e["before_after"]; o += ["**The boundary changed.** Before: %s. Now: %s." % (" | ".join(b["verses_before"]), " | ".join(b["verses_after"])), ""]
    o += ["**Doubts you must report:** " + ("; ".join(x for x in ("the confidence stands at %s" % e["before_after"]["confidence_after"].replace("_", "-") if d["confidence_below_high"] else "", "a question was sent on (%s)" % ", ".join(d["sent_on"]) if d["sent_on"] else "", "unsure at an edge of this passage before seeing our rows: " + u if u else "") if x) or "none on record") + ".", ""]
    for i, x in e["facts"].items(): o += ["**[%s] %s%s** (%s): %s" % (i, x["who"][0].upper() + x["who"][1:], ", " + x["when"] if x.get("when") else "", FILE(x), X[i]), ""]
    return "\n".join(o)
F = [e for e in F if ONLY is None or e["decision_id"][-3:] in ONLY]; XS = [words(e) for e in F]; T = [one(e, x) for e, x in zip(F, XS)]; tot = sum(len(t.encode()) for t in T); XX = {e["decision_id"]: x for e, x in zip(F, XS)}; G = [[] for _ in range(N)]; run = 0
for e, t in zip(F, T): G[min(N - 1, int(run * N / tot))].append((e, t)); run += len(t.encode())
for i, g in enumerate(G, N0):
    s = "# Facts for the stories, share %d of %d: Matthew %s to %s\n\n" % (i, NT, g[0][0]["row_now"]["span"], g[-1][0]["row_now"]["span"]) + "\n".join(t for _, t in g); (O / ("T%d_facts.md" % i)).write_bytes(s.encode("utf-8")); (O / ("T%d_ids.json" % i)).write_bytes((json.dumps({e["decision_id"][-3:]: {"span": e["row_now"]["span"], "next": e["next"], "length": e["story_length"], "moved": e["moved"], "judged": any(i[0] == "J" for i in e["facts"]), "confirm": any("confirm reader" in p["who"] for p in e["positions"]), "readers": e["readers"], "doubt": e["doubt"], "facts": {i: {"who": x["who"], "note": x.get("note"), "text": XX[e["decision_id"]][i]} for i, x in e["facts"].items()}, "refs": sorted(set(re.findall(r"\d+:\d+", t)))} for e, t in g}, indent=0) + "\n").encode()); print(i, len(g), "entries", len(s.encode()), "bytes", {x: sum(e["story_length"] == x for e, _ in g) for x in sorted({e["story_length"] for e, _ in g})})
