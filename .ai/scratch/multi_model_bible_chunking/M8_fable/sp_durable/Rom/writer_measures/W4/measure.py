import sys, json, re
sys.dont_write_bytecode = True
SPR = r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Rom"
sys.path.insert(0, SPR + "/tools")
import rom_lib as R
w = R.load_witnesses(); rp = w["rp"]; sbl = w["sbl"]
order = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
rng = order[order.index((6, 14)):order.index((8, 18)) + 1]
sk = {x: R.skeleton(rp[x]).split() for x in rng}
def stem(st, span):
    return [("%d:%d" % x) for x in span if any(t.startswith(st) for t in sk[x])]
def span(a, b): return order[order.index(a):order.index(b) + 1]
print("ourLord last3:", {"%d:%d" % x: sk[x][-3:] for x in rng if any(t.startswith("κυρι") for t in sk[x][-3:]) and "ημων" in sk[x][-3:]})
print("verse-initial 2 words 8:1-8:9:", {"%d:%d" % x: sk[x][:2] for x in span((8,1),(8,9))})
for st in ["υι", "τεκν", "κληρονομ", "συγκληρονομ", "πασχ", "συμπασχ", "παθ", "δοξ", "συνδοξ", "τελο", "αγαθ", "οικ", "ευρισκ"]:
    print(st, stem(st, rng))
print("dia tes entoles:", ["%d:%d" % x for x in rng if "δια της εντολης" in " ".join(sk[x])])
for ph in ["νομω του θεου", "νομω θεου", "νομω της αμαρτιας", "νομω αμαρτιας", "νομου της αμαρτιας"]:
    print(ph, ["%d:%d" % x for x in rng if ph in " ".join(sk[x])])
print("refrain 7:17 in 7:20:", " ".join(R.skeleton("οὐκέτι ἐγὼ κατεργάζομαι αὐτό, ἀλλ’ ἡ οἰκοῦσα ἐν ἐμοὶ ἁμαρτία").split()) in " ".join(sk[(7,20)]))
print("6:14 antithesis in 6:15 bytes:", "ὑπὸ νόμον, ἀλλ’ ὑπὸ χάριν" in rp[(6,14)], "ὑπὸ νόμον, ἀλλ’ ὑπὸ χάριν" in rp[(6,15)])
print("8:1 plus phrase in 8:4:", "μὴ κατὰ σάρκα περιπατοῦσιν, ἀλλὰ κατὰ πνεῦμα" in rp[(8,1)], "μὴ κατὰ σάρκα περιπατοῦσιν, ἀλλὰ κατὰ πνεῦμα" in rp[(8,4)])
print("pneuma stem P15 vs P16:", stem("πνευμ", span((7,7),(7,25))), len(stem("πνευμ", span((8,1),(8,17)))))
print("2nd plural pronoun ὑμεῖς/υμιν/υμων 8:1-8:17:", ["%d:%d" % x for x in span((8,1),(8,17)) if set(sk[x]) & {"υμεις","υμιν","υμων","υμας"}])
print("first sg ἐγώ/με/μοι/μου 7:7-8:17:", ["%d:%d" % x for x in span((7,7),(8,17)) if set(sk[x]) & {"εγω","με","μοι","μου","εμοι","εμε"}])
d = json.load(open(SPR + "/rom_device_inventory.json", encoding="utf-8"))
for f in ["ho_nomos_legei", "charis_to_theo", "ouk_oidate_any", "adelphoi_mou", "adelphoi_any", "thanksgiving_eucharisto", "e_agnoeite", "ara_oun", "nyni_de", "ti_oun_bare", "ti_oun_eroumen", "me_genoito"]:
    e = d["formulae"].get(f)
    if e: print(f, e["family"], "rp:", [v for v in e["verses_rp"] if v.split(":")[0] in "678" or v.startswith(("Rom.6","Rom.7","Rom.8"))][:12], "sbl:", [v for v in (e["verses_sbl"] or []) if v.startswith(("6:","7:","8:","Rom.6","Rom.7","Rom.8"))][:12], "disagree:", str(e.get("witness_disagreements"))[:200])
print(d["citation_sweep_constants"].get("family_role", {}).get("NYNI_DE"), d["citation_sweep_constants"].get("family_role", {}).get("VOCATIVE"))
