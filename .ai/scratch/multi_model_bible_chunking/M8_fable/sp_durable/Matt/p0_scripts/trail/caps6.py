"""How many of our breaks fall where SBLGNT (and RP) opens the verse with a capital letter, and who drew them in its own first division. The first letter counts, whatever sign or quotation mark stands before it.
usage: caps.py SP SEEN_TOOL_JSON OUT.json"""
import collections, json, re, sys
from pathlib import Path
B = Path(sys.argv[1]) / "Matt"; J = lambda p: json.loads(p.read_text(encoding="utf-8"))
def wit(n):
    o = {}
    for l in (B / n).read_text(encoding="utf-8").split("\n"):
        m = re.match(r"Matt\.(\d+)\.(\d+)\t(.*)", l)
        if m and m[3].strip(): o[(int(m[1]), int(m[2]))] = m[3]
    return o
cap = lambda t: next((c for c in t if c.isalpha()), "x").isupper(); W = {"sbl": wit("Matt_sbl.txt"), "rp": wit("Matt_rp.txt")}; k = lambda s: tuple(map(int, s.split(":")))
def starts(n): return [tuple(map(int, re.findall(r"\.(\d+)\.(\d+)", json.loads(l)["span"])[0])) for l in (B / "review/r1" / n).read_text(encoding="utf-8").split("\n") if l]
def marks(folder):
    m = set()
    for d in folder:
        for p in sorted((B / "decision_trail/readers" / d).glob("S[0-9][0-9].json")): m |= {k(x.split("/")[1]) for x in J(p)["seams"]}
    return m
M = {"blind Sonnet reader": marks(["RS/S1", "RS/S2", "RS/S3"]), "blind Fable reader": marks(["RF/F1", "RF/F2", "RF/F3"])}; C = collections.defaultdict(set); T = collections.defaultdict(set)
for n in range(1, 7):
    for q in J(B / ("review/r1/confirm/packet_%d/todo_C%d.json" % (1 if n < 5 else 2 if n < 6 else 3, n)))["parts"]:
        new = {k(v) for g in q["passages"] for v in g["verses"][1:]} - T["confirm reader C%d" % n]; T["confirm reader C%d" % n] |= new  # a verse counts at the first part whose text holds it, as in shown_before.v1.json
        C["confirm reader C%d" % n] |= new & {k(s["at"]) for g in J(B / ("review/r1/confirm/C%d/E%02d.json" % (n, q["part"])))["passages"] for s in g["starts"]}
o = {"schema": "m8_matt_capitals.v1", "book": "Matt", "editions": {}}
for e in ("sbl", "rp"):
    V = W[e]; caps = {v for v in V if cap(V[v])}; S0 = starts("reviewed_rows.jsonl"); S3 = starts("rows_fixed.b3.jsonl"); r = {"verses": len(V), "verses_opening_with_a_capital": len(caps), "our_207_first_passages": {"open_with_a_capital": len(set(S0) & caps), "without": len(set(S0) - caps)}, "readers": {}}
    a, b = set(S0) & caps, set(S0) - caps; x = caps - set(S0)
    for n, m in M.items(): r["readers"][n] = {"drew_with_capital": "%d of %d" % (len(m & a), len(a)), "drew_without": "%d of %d" % (len(m & b), len(b)), "capitals_where_we_have_no_break": "%d of %d" % (len(m & x), len(x)), "its_own_breaks_without_a_capital_anywhere": len(m - caps)}
    for n in sorted(C):
        a, b, x = (z & T[n] for z in (set(S3) & caps, set(S3) - caps, caps - set(S3))); m = C[n]; r["readers"][n] = {"drew_with_capital": "%d of %d" % (len(m & a), len(a)), "drew_without": "%d of %d" % (len(m & b), len(b)), "capitals_where_we_have_no_break": "%d of %d" % (len(m & x), len(x)), "its_own_breaks_without_a_capital_anywhere": len(m - caps)}
    if e == "sbl": r["of_the_first_passages_without_a_capital_no_longer_a_break"] = [{"at": "%d:%d" % v, "drawn_first_by": [n for n, m in list(M.items()) + list(C.items()) if v in m]} for v in sorted((set(S0) - caps) - set(S3))]
    if e == "sbl": r["our_breaks_without_a_capital"] = [{"at": "%d:%d" % v, "drawn_first_by": [n for n, m in list(M.items()) + list(C.items()) if v in m], "opens": " ".join(V[v].split()[:5]) if v in V else None} for v in sorted(set(S3) - caps)]
    o["editions"][e] = r
open(sys.argv[2], "wb").write((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
for e, r in o["editions"].items():
    print(e, r["verses"], r["verses_opening_with_a_capital"], r["our_207_first_passages"]); [print("   ", n, v) for n, v in r["readers"].items()]
print("gone since:", [(x["at"], x["drawn_first_by"]) for x in o["editions"]["sbl"]["of_the_first_passages_without_a_capital_no_longer_a_break"]]); L = o["editions"]["sbl"]["our_breaks_without_a_capital"]; print(len(L), "now without a capital:", ", ".join("%s(%s)" % (x["at"], "/".join(n.split()[-1] if "confirm" in n else n.split()[1][0] for n in x["drawn_first_by"]) or "-") for x in L))
