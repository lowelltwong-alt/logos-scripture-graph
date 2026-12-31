"""Which places had each reader of Luke been shown before it made its own first division, and how did it mark them? Counted from the briefs, the packets and the readers' own files. A place is the verse that would open a passage.
usage, from SP: count_shown.py OUT.json   (prints a short table)"""
import collections, hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); B = Path("Luke"); R1 = B / "review/r1"; T = B / "decision_trail/readers"
J = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); k = lambda s: tuple(map(int, s.split(":"))); sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
V = [m[1] for m in re.finditer(r"(?m)^Luke\.(\d+\.\d+)\t", (B / "Luke_web.txt").read_text(encoding="utf-8"))] if (B / "Luke_web.txt").exists() else []
V = [v.replace(".", ":") for v in V] or None
if V is None:
    top = {}
    for r in (json.loads(l) for l in (B / "close/rows_final.v5.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()):
        for c, z in re.findall(r"\.(\d+)\.(\d+)", r["span"]): top[int(c)] = max(top.get(int(c), 0), int(z))
    V = ["%d:%d" % (c, z) for c in sorted(top) for z in range(1, top[c] + 1)]
IX = {v: i for i, v in enumerate(V)}; nxt = lambda v: V[IX[v] + 1] if IX[v] + 1 < len(V) else None  # noqa: E731
def spans(p): return sorted(((":".join(x[0]), ":".join(x[-1])) for x in (re.findall(r"\.(\d+)\.(\d+)", json.loads(l)["span"]) for l in Path(p).read_text(encoding="utf-8").splitlines() if l.strip())), key=lambda s: k(s[0]))
FIRST, NOW = [s[0] for s in spans(B / "close/rows_final.v1.jsonl")][1:], [s[0] for s in spans(B / "close/rows_final.v5.jsonl")][1:]
def full(a, b): return a, b if ":" in b else a.split(":")[0] + ":" + b
def marks(p):
    d = J(p); f = lambda x: (x if isinstance(x, str) else x["seam"]).split("/")[-1]; return {f(x) for x in d.get("seams", [])}, {f(x) for x in d.get("unsure", [])}  # noqa: E731
PK = {p["n"]: p["range"] for q in ("packets", "joins/packets") for p in J(R1 / q / "packets.json")["packets"]}; OUT = {"schema": "m8_luke_shown_before.v1", "what_a_place_is": "the verse that would open a passage", "our_breaks_first_division": len(FIRST), "our_breaks_now": len(NOW), "verse_starts": len(V) - 1, "blind_readers": {}, "confirm_readers": {}}
def refs(t): return {x for a, b in re.findall(r"(?<![\d.:/-])(\d{1,2}:\d+)[-/](\d+(?::\d+)?)(?![\d:])", t) for x in full(a, b)}
def edges(t):
    """each place a text of the form a:b-c:d or Luke.a.b-Luke.c.d or a:b/c:d shows as a passage edge"""
    e = {}
    for a, b in re.findall(r"(?<![\d.:/-])(\d{1,2}:\d+)-(\d+(?::\d+)?)(?![\d:])", t) + [(a.replace(".", ":"), b.replace(".", ":")) for a, b in re.findall(r"Luke\.(\d+\.\d+)-Luke\.(\d+\.\d+)", t)]:
        a, b = full(a, b)
        if a in IX and b in IX: e.setdefault(a, "%s-%s" % (a, b)); e.setdefault(nxt(b), "%s-%s" % (a, b))
    for a, b in re.findall(r"(?<![\d.:/-])(\d{1,2}:\d+)/(\d+(?::\d+)?)(?![\d:])", t):
        a, b = full(a, b)
        if a in IX and b in IX: e.setdefault(b, "%s/%s" % (a, b))
    e.pop(None, None); e.pop("1:1", None); return e
def cell(ps, D, U): return {"places": len(ps), "drew": sum(p in D for p in ps), "unsure_only": sum(p in U - D for p in ps), "unsure_at_all": sum(p in U for p in ps), "not_marked": sum(p not in D | U for p in ps)}
def ctx(p):
    """the places where a packet's "(context)" marks start or stop"""
    q = [(m[1], bool(m[2])) for m in re.finditer(r"(?m)^## (\d+:\d+)( \(context\))?$", p.read_text(encoding="utf-8"))]; return {b[0] for a, b in zip(q, q[1:]) if a[1] != b[1]}
ALL, LANE = {}, {}
for w, lanes in (("RS", ("S1", "S2", "S3")), ("RF", ("F1", "F2", "F3")), ("RJ", ("J",))):
    D, U, HOW, SCOPE, LL = set(), set(), collections.defaultdict(set), set(), {}
    for l in lanes:
        d = T / {"RJ": "RS"}.get(w, w) / l; br = B / ("review/BRIEF_READER_%s.md" % l); t = br.read_text(encoding="utf-8"); sh, sc, dd, uu = {}, set(), set(), set()
        ns = sorted(int(p.stem[1:]) for p in d.glob("S[0-9][0-9].json")); lines = t.split("\n")
        for x in lines:
            ex = '"seams": ["7:30' in x or "in the form `[" in x
            for v, s in edges(x).items():
                if ex: sh.setdefault(v, set()).add("example")
                elif re.search(r"packets?\b|sitting", x) and s.replace("-", " ") in {PK[n].replace("-", " ") for n in PK} | {"%s %s" % (PK[a].split("-")[0], PK[b].split("-")[1]) for a in PK for b in PK}: sh.setdefault(v, set()).add("edge of a packet or sitting")
        for n in ns:
            f = R1 / ("joins/packets" if n > 90 else "packets") / ("P%02d_text.md" % n)
            for v in ctx(f): sh.setdefault(v, set()).add("(context)")
            a, b = PK[n].split("-"); sc |= {v for v in V[IX[a]:IX[b] + 1]} | ({nxt(b)} if nxt(b) else set())
            x, y = marks(d / ("S%02d.json" % n)); dd |= x; uu |= y
        LL[l] = (sh, sc - {"1:1"}, dd, uu)
    # a place that two sittings covered counts by the sitting that had not been shown it; it is "shown" only where every sitting that covered it had been
    for v in {v for x in LL.values() for v in x[1]}:
        cov = [x for x in LL.values() if v in x[1]]; free = [x for x in cov if v not in x[0]]; SCOPE.add(v); use = free or cov
        if any(v in x[2] for x in use): D.add(v)
        if any(v in x[3] for x in use): U.add(v)
        if not free: HOW[v] = {h for x in cov for h in x[0][v]}
    for l, x in LL.items(): LANE[l] = {"shown": {v: sorted(h) for v, h in sorted(x[0].items(), key=lambda z: k(z[0])) if v in x[1]}, "drew": sorted((v for v in x[2] if v in IX), key=k), "unsure": sorted((v for v in x[3] if v in IX), key=k)}
    ALL[w] = (D & set(V), U & set(V), HOW, SCOPE); S = set(HOW)
    OUT["blind_readers"][{"RS": "Sonnet, sittings S1 to S3", "RF": "Fable, sittings F1 to F3", "RJ": "Sonnet, the sitting on the two joins (J)"}[w]] = {
        "shown_and_ours": {v: sorted(HOW[v]) for v in sorted(S & set(FIRST), key=k)}, "shown_and_not_ours": {v: sorted(HOW[v]) for v in sorted(S - set(FIRST), key=k)}, 
        "ours_shown": cell(S & set(FIRST) & SCOPE, D, U), "ours_not_shown": cell((set(FIRST) - S) & SCOPE, D, U), "others_shown": cell((S - set(FIRST)) & SCOPE, D, U), "others_not_shown": cell((SCOPE - set(FIRST)) - S, D, U)}
(DS, US, HS, SS), (DF, UF, HF, SF) = ALL["RS"], ALL["RF"]; SHE = set(HS) | set(HF)
def agree(ps): a = {v for v in ps if v in DS}; b = {v for v in ps if v in DF}; return {"places": len(ps), "both_drew": len(a & b), "one_drew": len(a ^ b), "neither_drew": len(set(ps) - a - b), "same_answer_drew_or_not": len(ps) - len(a ^ b), "both_unsure": len({v for v in ps if v in US and v in UF})}
al = set(V[1:]); OUT["agreement_of_the_two_blind_readers"] = {n: agree(s) for n, s in (("our breaks, all", set(FIRST)), ("our breaks, shown to either", set(FIRST) & SHE), ("our breaks, shown to neither", set(FIRST) - SHE), ("every place at least one of them drew", (DS | DF) & al), ("the same, without places shown to either", ((DS | DF) & al) - SHE), ("all other places, shown to neither", al - set(FIRST) - SHE))}
OUT["sittings"] = LANE; OUT["shown_to_either"] = {v: {"Sonnet": sorted(HS.get(v, [])), "Fable": sorted(HF.get(v, []))} for v in sorted(SHE, key=k)}
# confirm readers of the first fix round
pl = (B / "book_strategy_Luke.md").read_text(encoding="utf-8"); sec = {}; cur = None
for x in pl.split("\n"):
    m = re.match(r"## §?(\d+)", x)
    if m or x.startswith("## "): cur = m[1] if m else None
    if cur: sec.setdefault(cur, []).append(x)
par = {v: s for q in ("3", "5", "6", "7") for v, s in edges("\n".join(sec.get(q, []))).items()}; OUT["plan_sections_found"] = {q: len(v) for q, v in sec.items()}; tab = {}
for x in sec.get("5", []) + sec.get("6", []): 
    m = re.match(r"\|\s*\**P(\d+)\**\s*\|\s*`?(\d+:\d+)-(\d+(?::\d+)?)", x)
    if m: a, b = full(m[2], m[3]); tab[a] = "P" + m[1]
tab.pop("1:1", None); DG, ST, LS = {}, set(), {}
for q in sorted((R1 / "confirm_v3").glob("C[0-9]/D[0-9][0-9].json")):
    for x in J(q)["places"]: DG[x["at"]] = x["turn"]
nc = 0
for q in sorted((R1 / "confirm_v3").glob("P[0-9][0-9]_text.md")):
    t = q.read_text(encoding="utf-8"); nc += t.count("(context)"); body, lst = t.split("## Places to judge")
    for s in re.split(r"(?m)^---$", body):
        h = re.findall(r"(?m)^## (\d+:\d+)", s)
        if h: ST |= {h[0]} | ({nxt(h[-1])} - {None})
    for v in re.findall(r"(?<![\d:])\d+:\d+", lst): LS[v] = q.name[:3]
ST.discard("1:1"); ANS = lambda ps: {"places": len(ps), **{t: sum(DG.get(v) == t for v in ps) for t in ("yes", "close", "no")}, "no_answer": sum(v not in DG for v in ps)}  # noqa: E731
o, l = set(NOW), set(LS); br = {q: sorted(edges(re.sub(r"\b30:\d+\S*", "", (B / ("review/BRIEF_CONFIRM_%s.md" % q)).read_text(encoding="utf-8")))) for q in ("C1", "C2", "C3")}
OUT["confirm_readers"] = {"context_marks_in_their_15_text_files": nc, "places_their_briefs_name": br, "places_on_their_lists": len(l), "of_them_ours": len(l & o), "stretch_edges": len(ST), "stretch_edges_that_are_our_breaks": sorted(ST & o, key=k), "stretch_edges_that_are_our_breaks_and_were_asked": sorted(ST & o & l, key=k), "plan_parents_in_the_table": len(tab), "our_breaks_that_are_a_parent_edge_in_the_plan": len(set(tab) & o), "our_breaks_the_plan_names_as_an_edge_or_cut_anywhere_in_what_they_read": len(set(par) & o),
    "answers": {"ours, named in the plan": ANS(l & o & set(par)), "ours, a stretch edge and not in the plan": ANS((l & o & ST) - set(par)), "ours, neither": ANS((l & o) - set(par) - ST), "ours, all": ANS(l & o), "not ours, named in the plan": ANS((l - o) & set(par)), "not ours, not in the plan": ANS(l - o - set(par))}, "asked_ours_shown": {v: ([par[v] + " in the plan"] if v in par else []) + (["the edge of a stretch of text"] if v in ST else []) for v in sorted(l & o & (set(par) | ST), key=k)}}
OUT["files"] = {str(p).replace("\\", "/"): sha(p) for p in [B / "book_strategy_Luke.md", R1 / "packets/packets.json", R1 / "joins/packets/packets.json"] + [B / ("review/BRIEF_READER_%s.md" % x) for x in "S1 S2 S3 J F1 F2 F3".split()] + [B / ("review/BRIEF_CONFIRM_%s.md" % x) for x in ("C1", "C2", "C3")]}
with open(sys.argv[1], "wb") as h: h.write((json.dumps(OUT, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
for n, x in OUT["blind_readers"].items(): print(n, "| shown and ours", list(x["shown_and_ours"]), "| shown, not ours", list(x["shown_and_not_ours"])); [print("   ", q, x[q]) for q in ("ours_shown", "ours_not_shown", "others_shown", "others_not_shown")]
for n, x in OUT["agreement_of_the_two_blind_readers"].items(): print("AGREE", n, x)
print("J", LANE["J"]); c = OUT["confirm_readers"]; [print("CONFIRM", q, c[q]) for q in c if q not in ("answers", "asked_ours_shown")]; [print("   ", n, x) for n, x in c["answers"].items()]; print(OUT["plan_sections_found"], len(V))
