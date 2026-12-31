"""Facts for the finds: places by dictionary number, with the words, both editions. usage: pc_facts.py SP_MATT"""
import json, sys
from pathlib import Path
W = {"rp": [], "sbl": []}
for l in (Path(sys.argv[1]) / "lexical/matt_words.v1.jsonl").open(encoding="utf-8"):
    w = json.loads(l); W[w["witness"]].append((".".join(w["ref"].split(".")[1:]).replace(".", ":"), w["token"], tuple(w["lexeme_keys"] or w["strongs"]["value"] or ()), (w.get("parse_code") or {}).get("value") or ""))
def seq(name, *keys, gap=0, pc=None):
    for k in W:
        L = W[k]; o = []
        for i, x in enumerate(L):
            if not set(x[2]) & set(keys[0]) or (pc and pc not in x[3]): continue
            j, ok = i, True
            for q in keys[1:]:
                j = next((m for m in range(j + 1, min(j + 2 + gap, len(L))) if set(L[m][2]) & set(q)), None)
                if j is None: ok = False; break
            if ok: o.append("%s %s" % (x[0], " ".join(y[1] for y in L[i:j + 1])))
        print("%s [%s] %d: %s" % (name, k, len(o), " | ".join(o)[:900]))
seq("Jerusalem", ["G2419", "G2414"]); seq("Nazarene", ["G3480", "G3479"]); seq("eating participle", ["G2068", "G5315"], pc="V-"); seq("amen", ["G0281"], ["G3004"], ["G4771"], gap=2)
seq("friend", ["G2083"]); seq("loud voice", ["G5456"], ["G3173"], gap=1); seq("Then approaching", ["G5119"], ["G4334"], gap=1); seq("grieved", ["G3076"], ["G4970"], gap=1); seq("writings fulfilled", ["G4137"], ["G1124"], gap=2)
seq("grave", ["G5028"]); seq("counsel", ["G4824"], ["G2983"], gap=1); seq("counsel2", ["G2983"], ["G4824"], gap=2); seq("coming Jesus", ["G2064"], ["G2424"], gap=2, pc="V-2AAP"); seq("immediately", ["G2112"]); seq("elect", ["G1588"])
