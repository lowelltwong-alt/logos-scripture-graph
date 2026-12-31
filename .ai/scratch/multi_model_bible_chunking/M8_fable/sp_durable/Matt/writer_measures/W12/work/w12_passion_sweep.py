"""W12 phrase measurements over RP and SBLGNT (skeleton match, matt_lib.skeleton), plus marks per row span.
Writes work/passion_sweep_w12.json and prints a compact summary."""
import json, os, sys
sys.dont_write_bytecode = True
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
sys.path.insert(0, SP + r"\Matt\tools")
import matt_lib as R

wit = R.load_witnesses()
pm = R.load_pmarks()
order = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
sk = {w: {x: " " + " ".join(R.skeleton(t).split()) + " " for x, t in wit[w].items()} for w in ("rp", "sbl")}

def find(phrase):
    q = " " + " ".join(R.skeleton(phrase).split()) + " "
    return {w: ["%d:%d" % x for x in order if x in sk[w] and q in sk[w][x]] for w in ("rp", "sbl")}

PHR = {
 "phone_megale": "φωνῇ μεγάλῃ",
 "basileus_ton_ioudaion": "βασιλεὺς τῶν Ἰουδαίων",
 "basileu_ton_ioudaion": "βασιλεῦ τῶν Ἰουδαίων",
 "basileus_israel": "βασιλεὺς Ἰσραήλ",
 "huios_tou_theou": "υἱὸς εἶ τοῦ θεοῦ",
 "theou_eimi_huios": "θεοῦ εἰμι υἱός",
 "theou_huios": "θεοῦ υἱὸς",
 "mechri_tes_semeron": "μέχρι τῆς σήμερον",
 "heos_tes_semeron": "ἕως τῆς σήμερον",
 "esan_de_ekei": "Ἦσαν δὲ ἐκεῖ",
 "en_de_ekei": "Ἦν δὲ ἐκεῖ",
 "opsias_de_genomenes": "Ὀψίας δὲ γενομένης",
 "apo_tou_staurou": "ἀπὸ τοῦ σταυροῦ",
 "soson_seauton": "σῶσον σεαυτόν",
 "ton_lithon": "τὸν λίθον",
 "ton_taphon": "τὸν τάφον",
 "tou_taphou": "τοῦ τάφου",
 "meta_treis_hemeras": "Μετὰ τρεῖς ἡμέρας",
 "te_trite_hemera": "τῇ τρίτῃ ἡμέρᾳ",
 "tes_trites_hemeras": "τῆς τρίτης ἡμέρας",
 "kai_idou": "Καὶ ἰδού",
 "me_phobeisthe": "Μὴ φοβεῖσθε",
 "eis_ten_galilaian": "εἰς τὴν Γαλιλαίαν",
 "proago_galilee": "προάξω ὑμᾶς εἰς τὴν Γαλιλαίαν",
 "egerthe_apo_ton_nekron": "Ἠγέρθη ἀπὸ τῶν νεκρῶν",
 "synteleias_tou_aionos": "συντελείας τοῦ αἰῶνος",
 "to_soma": "τὸ σῶμα",
 "tote_hoi_stratiotai": "οἱ στρατιῶται",
 "stratiotais": "τοῖς στρατιώταις",
 "ho_planos": "ὁ πλάνος",
 "plane": "πλάνη",
 "arguria": "ἀργύρια",
 "symboulion_labontes": "συμβούλιον",
 "en_te_hagian_polin": "τὴν ἁγίαν πόλιν",
 "hora_enate": "ἐνάτην ὥραν",
 "hekte_hora": "ἕκτης ὥρας",
 "chlamys": "χλαμύδα",
 "ton_kalamon": "κάλαμον",
 "tas_kephalas": "κεφαλὰς",
 "kephale_autou": "τὴν κεφαλὴν αὐτοῦ",
 "kineo_heads": "κινοῦντες",
 "katabatho": "καταβάτω",
 "katabethi": "κατάβηθι",
 "ton_naon": "τὸν ναὸν",
 "tou_naou": "τοῦ ναοῦ",
 "en_trisin_hemerais": "ἐν τρισὶν ἡμέραις",
 "ho_kataluon": "Ὁ καταλύων",
 "eis_to_oros": "εἰς τὸ ὄρος",
 "panta_ta_ethne": "πάντα τὰ ἔθνη",
 "eis_to_onoma": "εἰς τὸ ὄνομα",
 "edothe_moi": "Ἐδόθη μοι",
 "pasa_exousia": "πᾶσα ἐξουσία",
 "meth_hymon_eimi": "μεθ’ ὑμῶν εἰμι",
 "amen_final": "αἰῶνος. Ἀμήν",
}
res = {k: find(v) for k, v in PHR.items()}
# marks per candidate row span
ROWS = [("27:27", "27:31"), ("27:32", "27:37"), ("27:38", "27:44"), ("27:45", "27:50"), ("27:51", "27:54"),
        ("27:55", "27:56"), ("27:57", "27:61"), ("27:62", "27:66"), ("28:1", "28:8"), ("28:9", "28:10"),
        ("28:11", "28:15"), ("28:16", "28:20")]
def k(x): return "Matt.%d.%d" % x
rp_p = set(pm["rp_paragraph_starts"]); web_p = set(pm["web_paragraph_starts"])
web_mid = set(e if isinstance(e, str) else e.get("ref") for e in pm["web_paragraph_midverse"])
signs = set(pm["sbl_variant_sites"]); diff = set(pm["rp_sbl_differences"]); fn = set(pm["web_footnote_verses"])
spans = []
for a, b in ROWS:
    s = tuple(int(n) for n in a.split(":")); e = tuple(int(n) for n in b.split(":"))
    vs = order[order.index(s):order.index(e) + 1]
    nxt = order[order.index(e) + 1] if order.index(e) + 1 < len(order) else None
    prv = order[order.index(s) - 1]
    lab = lambda x: "%d:%d" % x
    spans.append({
        "span": "%s-%s" % (a, b), "n": len(vs),
        "prev": lab(prv), "next": lab(nxt) if nxt else None,
        "rp_pilcrow_first": k(s) in rp_p, "web_par_first": k(s) in web_p,
        "rp_pilcrow_inside": [lab(x) for x in vs[1:] if k(x) in rp_p],
        "web_par_inside": [lab(x) for x in vs[1:] if k(x) in web_p],
        "web_mid_inside": [lab(x) for x in vs if k(x) in web_mid],
        "rp_pilcrow_next": (k(nxt) in rp_p) if nxt else None,
        "web_par_next": (k(nxt) in web_p) if nxt else None,
        "signs": [lab(x) for x in vs if k(x) in signs],
        "diffs": [lab(x) for x in vs if k(x) in diff],
        "footnotes": [lab(x) for x in vs if k(x) in fn],
        "web_last": wit["web"][e][-60:],
    })
json.dump({"phrases": res, "spans": spans}, open(os.path.join(os.path.dirname(__file__), "passion_sweep_w12.json"), "w",
                                                   encoding="utf-8"), ensure_ascii=False, indent=1)
for kk, v in res.items():
    print("%-24s rp=%s | sbl=%s" % (kk, " ".join(v["rp"]), " ".join(v["sbl"]) if v["sbl"] != v["rp"] else "same"))
for s in spans:
    print(json.dumps(s, ensure_ascii=False))
