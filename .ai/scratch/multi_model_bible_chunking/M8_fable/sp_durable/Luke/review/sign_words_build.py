import json, sys
W = json.load(open(sys.argv[1], encoding="utf-8")); W.setdefault("131", {})["22:39"] = ["μαθηταί"]; o = {}
for l in open(sys.argv[2], encoding="utf-8"):
    d, rest = l.strip().split(" ", 1); o[d] = {}
    for x in rest.split("; "):
        v, g = x.split(" ", 1); g = g.split(" = "); w = W[d][v]
        if len(g) != len(w): sys.exit("%s %s: %d glosses, %d words" % (d, v, len(g), len(w)))
        o[d][v] = [[a, b] for a, b in zip(g, w)]
assert {d: set(v) for d, v in o.items()} == {d: set(v) for d, v in W.items()}, [(d, set(W.get(d, {})) ^ set(o.get(d, {}))) for d in set(W) | set(o) if set(W.get(d, {})) != set(o.get(d, {}))]
o["scenes"] = {"019": ["the pinnacle"], "035": ["the ancestors", "the full"], "039": ["the way into Capernaum"], "042": ["the messenger"], "045": ["rock", "the road"], "048": ["the shore"], "063": ["Father and Son"], "067": ["fathers and sons"], "072": ["the graves"], "088": ["one elided vowel"], "089": ["ποιῇς δοχήν"], "091": ["family and cross"], "093": ["the welcome"], "096": ["the gate"], "109": ["his return"], "112": ["the last of them"], "121": ["relatives"], "127": ["the same places: ⸂[τὸ ὑπὲρ ὑμῶν διδόμενον", "the start and τὸ ὑπὲρ ὑμῶν ἐκχυννόμενον]⸃", "the end", "the meal stand"], "135": ["God's right hand"], "115": ["the tribute story at seven places:"], "050": ["four words"], "117": ["this argument are"], "128": ["service"], "130": ["and after the quotation"]}
json.dump(o, open(sys.argv[3], "w", encoding="utf-8"), ensure_ascii=False, indent=0); print(sum(len(w) for d, v in o.items() if d != "scenes" for w in v.values()), "words")
