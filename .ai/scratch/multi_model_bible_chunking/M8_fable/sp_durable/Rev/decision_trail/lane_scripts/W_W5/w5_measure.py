"""w5_measure.py v2 (rev_writer_W5_a1#e1): measurements on the witnesses; no Greek typed, keys are token indices."""
import sys, json
sys.dont_write_bytecode = True
sys.path.insert(0, r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rev/tools")
import rev_lib as R
W = R.load_witnesses(); rp, sbl = W["rp"], W["sbl"]
inv = json.load(open(r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rev/rev_device_inventory.json", encoding="utf-8"))
csc = inv["citation_sweep_constants"]
sk = lambda t: R.skeleton(t).split()
out = {}
# M1: at each TRUMPET verse, does the token after the ordinal (index 3) equal the noun at 8:8 index 3?
noun = sk(rp[(8, 8)])[3]
tr = sorted(tuple(x) for x in csc["TRUMPET_PAIRS"])
out["M1_trumpet_verses"] = ["%d:%d" % x for x in tr]
out["M1_noun_after_ordinal"] = {"%d:%d" % x: {f: (sk(Wf[x])[3] == noun) for f, Wf in (("rp", rp), ("sbl", sbl))} for x in tr}
# M3: skeleton bigrams shared by RP 9:5 and RP 9:10, with indices
def bigr(t): return {(t[i], t[i + 1]): i for i in range(len(t) - 1)}
a, b = bigr(sk(rp[(9, 5)])), bigr(sk(rp[(9, 10)]))
out["M3_shared_bigrams_9_5_9_10"] = [{"i9_5": a[k], "i9_10": b[k]} for k in a if k in b]
a, b = bigr(sk(rp[(11, 9)])), bigr(sk(rp[(11, 11)]))
out["M4_shared_bigrams_11_9_11_11"] = [{"i11_9": a[k], "i11_11": b[k]} for k in a if k in b]
rng = lambda x: (8, 6) <= x <= (11, 14)
out["M7_VISION_in_W5"] = ["%d:%d" % tuple(x) for x in csc["VISION_PAIRS"] if rng(tuple(x))]
out["M7_AUDITION_in_W5"] = ["%d:%d" % tuple(x) for x in csc["AUDITION_PAIRS"] if rng(tuple(x))]
# M8: verses in 8:6-11:14 whose RP skeleton holds the verb of 8:13 index 1 (seeing) or index 3 (hearing)
see, hear = sk(rp[(8, 13)])[1], sk(rp[(8, 13)])[3]
order = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
out["M8_see_verb_rp"] = ["%d:%d" % x for x in order if rng(x) and see in sk(rp[x])]
out["M8_hear_verb_rp"] = ["%d:%d" % x for x in order if rng(x) and hear in sk(rp[x])]
print(json.dumps(out, ensure_ascii=False))
