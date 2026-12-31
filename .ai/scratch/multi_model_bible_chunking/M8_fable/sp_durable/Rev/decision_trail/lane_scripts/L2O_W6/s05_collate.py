import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = SP + r"\Rev"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2O_W6\work"
sys.path.insert(0, R + r"\tools")
import rev_lib as rl
wit = rl.load_witnesses()
print("witness keys", {k: len(v) for k, v in wit.items()})
web = rl.load_web_clean()
rows = [json.loads(x) for x in open(W + r"\W6_rows.copy.jsonl", encoding="utf-8") if x.strip()]
GR = r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05]"
RUN = re.compile(GR + r"(?:[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05\u0300-\u036f\u2019\u02bc\u00b7 ,;.\u2014]*" + r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05\u2019\u02bc])?")
def fields(r):
    for k, v in r.items():
        if isinstance(v, str): yield k, None, v
        elif isinstance(v, list):
            for i, x in enumerate(v):
                if isinstance(x, str): yield k, i, x
sk = rl.skeleton if hasattr(rl, "skeleton") else None
SIGNS = "\u2e00\u2e01\u2e02\u2e03"
def strip(s): return "".join(c for c in s if c not in SIGNS)
tot = bad = 0
allq = []
for r in rows:
    rid = r["decision_id"]
    for k, i, s in fields(r):
        for m in RUN.finditer(s):
            q = m.group(0)
            tot += 1
            after = s[m.end():m.end() + 30]
            mm = re.match(r"\s*\((rp|sbl|web):Rev\.(\d+)\.(\d+)\)", after)
            if mm: face, c, v, how = mm.group(1), int(mm.group(2)), int(mm.group(3)), "inline"
            else:
                mm = re.match(r"(rp|sbl):Rev\.(\d+)\.(\d+)(?!-)", s)
                if k == "boundary_evidence_refs" and mm: face, c, v, how = mm.group(1), int(mm.group(2)), int(mm.group(3)), "entry"
                else: face = None
            if face is None:
                cand = [(f, x) for f in ("rp", "sbl") for x in wit[f] if q in wit[f][x]]
                print("UNBOUND", rid, k, i, q, cand[:5]); bad += 1; continue
            t = wit[face].get((c, v))
            okb = t is not None and q in t
            wb = okb and bool(re.search(r"(?<!" + GR[:-1] + r"\u0300-\u036f])" + re.escape(q) + r"(?!" + GR[:-1] + r"\u0300-\u036f])", t))
            if not (okb and wb):
                bad += 1; print("MISS", rid, k, i, face, c, v, q, okb, wb)
            note = ""
            if face == "rp":
                st = wit["sbl"].get((c, v), "")
                if c == 13 and v == 1: st = wit["sbl"][(12, 18)] + " " + st
                a, b = " " + " ".join(sk(q).split()) + " ", " " + " ".join(sk(st).split()) + " "
                contig = a in b
                if not contig: note = "SBL-NOT-CONTIGUOUS"
                else:
                    # locate in the signed SBL text: sign within?
                    words = st.split(); ws = [sk(x).split() for x in words]; flat = [];
                    for ix, x in enumerate(ws):
                        for y in x: flat.append((y, ix))
                    aa = a.split(); n = len(aa); hits = []
                    for j in range(len(flat) - n + 1):
                        if [y for y, _ in flat[j:j + n]] == aa:
                            seg = words[flat[j][1]:flat[j + n - 1][1] + 1]
                            hits.append(any(ch in SIGNS for ch in " ".join(seg)))
                    note = "SBL-contiguous sign_in_segment=" + str(hits)
            allq.append((rid, k, i, face, c, v, q, note))
print("runs", tot, "bad", bad)
for x in allq:
    if x[3] == "rp" and ("NOT" in x[7] or "True" in x[7]): print("  DIFF", x)
print("sbl quotes:")
for x in allq:
    if x[3] == "sbl": print("  ", x[0], x[1], x[2], x[4], x[5], x[6])
json.dump(allq, open(W + r"\quotes.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=0)
print("== WEB verses");
for k in ((11,14),(11,15),(11,19),(12,8),(12,12),(12,17),(13,1),(13,4),(13,5),(13,7),(13,8),(13,12),(13,14),(13,18)):
    print(k, web[k])
for r in rows:
    for k, i, s in fields(r):
        for m in re.finditer("\u201c([^\u201d]+)\u201d\\s*\\((web):Rev\\.(\\d+)\\.(\\d+)", s):
            print("WEBQ", r["decision_id"], k, m.group(1), m.group(1) in web[(int(m.group(3)), int(m.group(4)))])
# word-form sweeps
def forms(word, face="rp", a=(11, 15), b=(13, 18)):
    t = sk(word).strip(); out = {}
    for x, txt in wit[face].items():
        if a <= x <= b:
            n = sk(txt).split().count(t)
            if n: out[f"{x[0]}:{x[1]}"] = n
    return out
def stems(st, face="rp", a=(11, 15), b=(13, 18)):
    out = {}
    for x, txt in wit[face].items():
        if a <= x <= b:
            n = [w for w in sk(txt).split() if w.startswith(st)]
            if n: out[f"{x[0]}:{x[1]}"] = n
    return out
src = {}
for x in allq: src.setdefault(x[6], 1)
for label, ref, ix in (("ophthe", (12, 1), 3), ("edothe", (13, 5), 1), ("eblethe", (12, 9), 1), ("poiei", (13, 16), 1), ("enoige", (11, 19), 1)):
    w = sk(wit["rp"][ref]).split()[ix]
    print(label, w, "RP", forms(w), "SBL", forms(w, "sbl"), "book RP", forms(w, "rp", (1, 1), (22, 21)))
dr = sk(wit["rp"][(12, 3)]).split()
print("dragon stem RP", stems(sk(wit["rp"][(12, 7)]).split()[-6][:5]), )
print("drak", {k: v for k, v in stems("δρακ").items()}, "SBL", {k: v for k, v in stems("δρακ", "sbl").items()})
print("polem", stems("πολεμ"), "SBL", stems("πολεμ", "sbl"))
print("seism 11:19 RP", [w for w in sk(wit["rp"][(11, 19)]).split() if w.startswith("σεισμ")], "SBL", [w for w in sk(wit["sbl"][(11, 19)]).split() if w.startswith("σεισμ")])
er = sk("ερημον"); print("eremon", forms(er))
print("emous 13:14 SBL", "εμουσ" in sk(wit["sbl"][(13, 14)]).split(), "RP", "εμουσ" in sk(wit["rp"][(13, 14)]).split())
print("ordinals in 12:1,12:3,12:12", [(x, [w for w in sk(wit['rp'][x]).split() if w.startswith(("πρωτ","δευτερ","τριτ","τεταρτ","πεμπτ","εκτ","εβδομ"))]) for x in ((12,1),(12,3),(12,12))])
print("11:14 pos", wit["rp"][(11, 14)].find("ἀπῆλθεν"), len(wit["rp"][(11, 14)]))
