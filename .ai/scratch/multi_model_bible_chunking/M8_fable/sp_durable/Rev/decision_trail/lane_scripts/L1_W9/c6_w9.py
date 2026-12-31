"""C6 light check (contiguity and sign-crossing in SBLGNT) for RP-cited Greek at difference verses; plus two byte facts. Writes argv[1]."""
import json, re, sys, importlib.util

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1_W9\work"
spec = importlib.util.spec_from_file_location("rev_lib", SP + r"\Rev\tools\rev_lib.py")
rl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rl)


def tsv(p):
    d = {}
    for ln in open(SP + p, encoding="utf-8").read().split("\n"):
        if ln:
            k, t = ln.split("\t", 1)
            d[tuple(int(x) for x in k.split(".")[1:])] = t
    return d


RP, SBL = tsv(r"\Rev\Rev_rp.txt"), tsv(r"\Rev\Rev_sbl.txt")
pm = json.load(open(SP + r"\Rev\pmarks_Rev.json", encoding="utf-8"))
DIFF = {tuple(int(x) for x in v.split(".")[1:]) for v in pm["rp_sbl_differences"]}
GRUN = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF](?:[\u0370-\u03FF\u1F00-\u1FFF\u0300-\u036F’ʼ,·;.]|\s(?=[\u0370-\u03FF\u1F00-\u1FFF]))*")
SIGNS = re.compile("[\u2E00-\u2E05]")


def sk(s):
    return " ".join(rl.skeleton(s).split())


def sbl_window(run, cv):
    toks = SBL[cv].split()
    target = sk(run)
    n = len(target.split())
    for i in range(len(toks)):
        for j in range(i + 1, min(len(toks), i + n + 3) + 1):
            if sk(" ".join(toks[i:j])) == target:
                return toks[i:j]
    return None


out = []
rows = [json.loads(l) for l in open(W + r"\W9_rows.jsonl", encoding="utf-8") if l.strip()]
tot = noncontig = signcross = 0
for r in rows:
    text = " ".join(v if isinstance(v, str) else " ".join(x for x in v if isinstance(x, str)) for v in r.values() if isinstance(v, (str, list)))
    seen = set()
    for m in re.finditer(r"(" + GRUN.pattern + r")\s*\(rp:Rev\.(\d+)\.(\d+)\)", text):
        run, cv = m.group(1).rstrip(" ,.;·"), (int(m.group(2)), int(m.group(3)))
        if cv not in DIFF or (run, cv) in seen:
            continue
        seen.add((run, cv))
        tot += 1
        w = sbl_window(run, cv)
        disc = ("sbl:Rev.%d.%d" % cv) in text
        if w is None:
            noncontig += 1
            out.append("NONCONTIG %s %d:%d disclosed_at_verse=%s | %s" % (r["decision_id"], cv[0], cv[1], disc, run))
        elif any(SIGNS.search(t) for t in w):
            signcross += 1
            out.append("SIGNCROSS %s %d:%d disclosed_at_verse=%s | %s || sbl: %s" % (r["decision_id"], cv[0], cv[1], disc, run, " ".join(w)))
out.insert(0, "RP-cited distinct runs at difference verses: %d; non-contiguous in SBLGNT: %d; contiguous but crossing a sign: %d" % (tot, noncontig, signcross))
out.append("RP 19:17 head: %r" % RP[(19, 17)][:40])
out.append("RP 20:1 head: %r" % RP[(20, 1)][:45])
out.append("abyss stem αβυσσ in RP 19:11-19:21: %s" % [v for v in RP if (19, 11) <= v <= (19, 21) and "αβυσσ" in rl.skeleton(RP[v])])
out.append("angel stem αγγελ in RP 19:11-21:9: %s" % [v for v in RP if (19, 11) <= v <= (21, 9) and "αγγελ" in rl.skeleton(RP[v])])
out.append("μετὰ τῶν ἀνθρώπων in RP 21:3: %s; in SBL 21:3: %s" % ("μετὰ τῶν ἀνθρώπων" in RP[(21, 3)], "μετὰ τῶν ἀνθρώπων" in SBL[(21, 3)]))
open(sys.argv[1], "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print("ok", tot, noncontig, signcross)
