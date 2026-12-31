import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W5\work"
sys.path.insert(0, SP + r"\Rev\tools")
import rev_lib
wit = rev_lib.load_witnesses(); RP, SBL = wit["rp"], wit["sbl"]
skel = rev_lib.skeleton
words, lem = {}, {}
with open(SP + r"\Rev\review\extracts\W5_word_study.v1.jsonl", encoding="utf-8") as f:
    for n, line in enumerate(f):
        if n == 0: continue
        o = json.loads(line)
        if "id" in o: words[o["id"]] = o
        else: lem[o["key"]] = o
out = []; P = out.append
def J(o, n=1500): return json.dumps(o, ensure_ascii=False)[:n]
# samples
for wid in ("rp:Rev.8.7:%d", "sbl:Rev.8.7:%d"):
    for i in range(40):
        o = words.get(wid % i)
        if o and "G0906" in o.get("lexeme_keys", []):
            P("WORD " + J(o, 2500)); break
o = lem["G3340"]
P("LEMMA G3340 keys %s" % list(o.keys()))
lx = o["lexicon"]
P("lexicon type %s len %s" % (type(lx).__name__, len(lx)))
if isinstance(lx, dict):
    for k2, v in lx.items(): P("  LEX %s: %s" % (k2, J(v, 900)))
else:
    for v in lx: P("  LEX: %s" % J(v, 900))
P("hebrew: " + J(o.get("hebrew"), 300)); P("see_also: " + J(o.get("see_also"), 300))
# counts of twin / parse fields
nt = sum(1 for w in words.values() if w.get("twin", {}).get("value"))
P("words %d with twin %d; sbl sample keys %s" % (len(words), nt, list(words["sbl:Rev.8.6:0"].keys())))
P("SBLWORD0 " + J(words["sbl:Rev.8.6:0"], 1800))
# strategy lines
for i, line in enumerate(open(SP + r"\Rev\book_strategy_Rev.md", encoding="utf-8").read().split("\n"), 1):
    if re.search(r"one-verse|8:5/8:6|8:12/8:13|9:12/9:13|9:21/10:1|11:14/11:15|10:11/11:1|\| P1[6-9] |\| P20 ", line):
        P("STRAT L%d: %s" % (i, line[:650]))
plan = json.load(open(SP + r"\Rev\strategy_plan_Rev.json", encoding="utf-8"))
P("cal_no_onset: " + J(plan["cal_no_onset"], 900))
P("part W5: " + J([p for p in plan["parts"] if p.get("id") == "W5" or p.get("part") == "W5"], 600))
P("lens: " + J(plan["lens"], 500))
# trumpet measure
for v in ((8, 7), (8, 8), (8, 10), (8, 12), (9, 1), (9, 13), (11, 15)):
    P("TRUMPET %s rp: %s | sbl: %s" % (v, " ".join(skel(RP[v]).split()[:5]), " ".join(skel(SBL[v]).split()[:5])))
# sign words
SIG = "\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05"
for v in sorted(SBL):
    if (8, 6) <= v <= (11, 15):
        ws = SBL[v].split()
        s = ["%d" % i for i, w in enumerate(ws) if any(c in SIG for c in w)]
        if s: P("SIGNS %d:%d sbl word idx %s" % (v[0], v[1], ",".join(s)))
# parse field census
import collections
c = collections.Counter()
for w in words.values():
    pd = w.get("parse_decoded", {})
    c[(w["witness"], pd.get("tier"), pd.get("src"), tuple(sorted((pd.get("value") or {}).keys())) if isinstance(pd.get("value"), dict) else type(pd.get("value")).__name__)] += 1
for k2, n in c.most_common(30): P("PD %s %d" % (str(k2), n))
c2 = collections.Counter()
for o in lem.values():
    lx = o["lexicon"]
    its = lx.items() if isinstance(lx, dict) else enumerate(lx)
    for k2, v in its:
        if isinstance(v, list):
            for e in v: c2[(str(k2), e.get("key"), e.get("tier"), e.get("src")) if isinstance(e, dict) else (str(k2), "?")] += 1
        elif isinstance(v, dict): c2[(str(k2), v.get("key"), v.get("tier"), v.get("src"))] += 1
for k2, n in c2.most_common(30): P("LEXKEY %s %d" % (str(k2), n))
open(W + r"\s03_out.txt", "w", encoding="utf-8", newline="\n").write("\n".join(out) + "\n")
print(len(out), sum(len(x) for x in out))
