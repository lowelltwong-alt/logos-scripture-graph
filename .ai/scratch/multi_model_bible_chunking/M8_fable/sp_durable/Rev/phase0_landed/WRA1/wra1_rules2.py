# WRA1 second-stage rules (count rules C, F, G; refinement R of the 1sg hold). Imports stage one.
import json, sys
from collections import Counter
import wra1_signal as S
gkey = S.gkey
G1OBL = {"μου","εμου","μοι","εμοι","με","εμε","εμαυτον","εμαυτου","εμαυτω","καμοι","καμε","εμην","εμησ","εμον","εμα","εμοισ","εμοσ","εμη"}
G1PLOBL = {"ημων","ημιν","ημασ"}
G2GEN = {"σου","υμων","σεαυτον","σεαυτου","σεαυτω"}
G3SGOBL = {"αυτου","αυτω","αυτον","αυτησ","αυτην","εαυτον","εαυτου","εαυτω","εαυτην","εαυτησ"}
G3PL = S.GP["3pl"] - {"αυται"}
NOMPL = {"οι","αι","τα","αυτοι","ουτοι","ταυτα","εκεινοι","παντεσ","παντα","πασαι","οιτινεσ","αιτινεσ","οσοι","οσα","αλλοι","λοιποι","πολλοι","α","τινεσ","δυο","αυτα","αυται"}
def stage2(c, v, sp):
    e = S.etoks(S.W["web"][(c, v)]); toks = S.gtoks(S.W[sp][(c, v)]); g = S.gsig(S.W[sp][(c, v)])
    ks = [k for _, k in toks]; tags = []; note = {}
    n = lambda words: sum(1 for w in e if w in words)
    m = lambda keys: sum(1 for k in ks if k in keys)
    a, b = n({"me","my","mine","myself"}), m(G1OBL)
    if a != b: tags.append("C:1sg-oblique %d/%d" % (a, b))
    a, b = n({"us","our","ours","ourselves"}), m(G1PLOBL)
    if a != b: tags.append("C:1pl-oblique %d/%d" % (a, b))
    a, b = n({"your","yours","yourself","yourselves"}), m(G2GEN)
    if a > b: tags.append("C:2-poss %d/%d" % (a, b))
    dpl = n({"them","their","theirs","themselves"}) - m(G3PL)
    dsg = n({"him","his","her","its","himself","herself","itself"}) - m(G3SGOBL)
    if dpl * dsg < 0: tags.append("F:3-number-swap pl%+d sg%+d" % (dpl, dsg))
    if "they" in e and not g["vfirm"]["3pl"] and not any(k in NOMPL for k in ks):
        tags.append("G:they-no-plural-subject" + ("(amb3pl)" if g["vamb"]["3pl"] else ""))
    # R: refine the 1sg hold. An augmented form (initial ε/η) ending σα/ξα/ψα/κα is FIRM 1sg; an augmented form
    # ending ον/ην/α stays ambiguous but is recorded as 'compatible' (it can be 1sg); anything else stays HELD.
    if any(w in S.EN["1sg"] for w in e) and not g["pro"]["1sg"] and not g["vfirm"]["1sg"]:
        amb = [gkey(x) for x in g["vamb"]["1sg"]]
        if any(k[0] in "εη" and k.endswith(("σα","ξα","ψα","κα")) for k in amb): note["R"] = "firm-aug-aor"
        elif any(k[0] in "εη" and k.endswith(("ον","ην","α")) for k in amb): note["R"] = "compat:" + ",".join(k for k in amb if k[0] in "εη")[:40]
        elif amb: note["R"] = "HELD:" + ",".join(amb)[:60]
        else: note["R"] = "RAISE"
    return tags, note
if __name__ == "__main__":
    out = {}; rc = Counter(); cnt = Counter()
    for (c, v) in S.allrefs():
        r = "%d.%d" % (c, v)
        t, nt = stage2(c, v, "rp")
        ts, _ = stage2(c, v, "sbl")
        out[r] = {"rp": t, "sbl": ts, "R": nt.get("R")}
        for x in t: cnt[x.split()[0]] += 1
        if nt.get("R"): rc[nt["R"].split(":")[0]] += 1
    json.dump(out, open("wra1_stage2.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    print(dict(cnt)); print("R", dict(rc))
    print("RAISED2:", " | ".join("%s %s" % (r, ";".join(d["rp"])) for r, d in out.items() if d["rp"]))
    print("R-nonfirm:", " | ".join("%s %s" % (r, d["R"]) for r, d in out.items() if d["R"] and d["R"] != "firm-aug-aor"))
