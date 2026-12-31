"""W8 measurements (rev_writer_W8_a1#e1). Every search key is built from witness bytes by token index; no Greek typed."""
import sys, json
sys.path.insert(0, r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\tools")
import rev_lib as R
W = R.load_witnesses(); rp, sbl = W["rp"], W["sbl"]
order = [(c, v) for c in sorted(R.LAST_VERSE) for v in range(1, R.LAST_VERSE[c] + 1)]
W8 = [x for x in order if (17, 1) <= x <= (19, 10)]
def key(c, v, i, j, w=rp): return R.skeleton(" ".join(w[(c, v)].split()[i:j]))
def sk(x, w=rp): return " " + R.skeleton(w[x]) + " "
def hits(k, verses, w=rp): return ["%d:%d" % x for x in verses if (" " + k + " ") in sk(x, w)]
def count(k, x, w=rp): return sk(x, w).count(" " + k + " ")
out = {}
out["eides_ch17"] = hits(key(17, 8, 3, 4), [x for x in order if x[0] == 17])            # 'you saw'
out["mia_hora_ch18"] = hits(key(18, 10, 22, 24), [x for x in order if x[0] == 18])
out["apo_makrothen_book"] = hits(key(18, 10, 0, 2), order)
out["ouai_ouai_book"] = hits(key(18, 10, 10, 12), order)
out["en_soi_eti_18_22_23"] = {"%d:%d" % x: count(key(18, 22, 12, 15), x) for x in [(18, 22), (18, 23)]}
out["ou_me_18_21_23"] = {"%d:%d" % x: count(key(18, 22, 9, 11), x) for x in [(18, 21), (18, 22), (18, 23)]}
out["legei_moi_W8"] = {"%d:%d" % x: count(key(17, 15, 1, 3), x) for x in W8 if count(key(17, 15, 1, 3), x)}
out["eipen_moi_W8"] = hits(key(17, 7, 1, 3), W8)
out["ekrinen_book"] = hits(key(18, 20, 14, 15), order)
out["aggel_stem_19_1_10"] = ["%d:%d" % x for x in W8 if x[0] == 19 and any(t.startswith(R.skeleton(rp[(17, 1)].split()[6])[:5]) for t in R.skeleton(rp[x]).split())]
out["aggel_stem_17_18"] = ["%d:%d" % x for x in W8 if x[0] in (17, 18) and any(t.startswith(R.skeleton(rp[(17, 1)].split()[6])[:5]) for t in R.skeleton(rp[x]).split())]
out["tou_arniou_W8"] = hits(key(19, 7, 12, 14), W8)
out["alethin_stem_19"] = ["%d:%d" % x for x in order if x[0] == 19 and x[1] <= 11 and any(t.startswith(R.skeleton(rp[(19, 2)].split()[1])[:6]) for t in R.skeleton(rp[x]).split())]
out["porn_stem_W8"] = ["%d:%d" % x for x in W8 if any(t.startswith(R.skeleton(rp[(17, 1)].split()[23])[:4]) for t in R.skeleton(rp[x]).split())]
out["epesen_count_18_2"] = {"rp": R.skeleton(rp[(18, 2)]).split().count(key(18, 2, 5, 6)), "sbl": R.skeleton(sbl[(18, 2)]).split().count(key(18, 2, 5, 6))}
# 17:9/17:10 verse division: SBLGNT 17:9's last words against RP 17:10's first words (skeleton multisets)
s9 = R.skeleton(" ".join(sbl[(17, 9)].split()[18:])).split(); r10 = R.skeleton(" ".join(rp[(17, 10)].split()[:4])).split()
out["sbl_17_9_tail_equals_rp_17_10_head_as_multiset"] = sorted(s9) == sorted(r10)
out["sbl_17_9_tail_in_rp_17_9"] = (" " + " ".join(s9) + " ") in sk((17, 9))
out["sbl_17_10_opens_with_rp_17_10_token4"] = R.skeleton(sbl[(17, 10)].split()[0]) == R.skeleton(rp[(17, 10)].split()[4])
# second-person singular forms in 18:9-18:24 (sou/soi/soy tokens, skeleton): which verses
k_sou, k_soi = key(18, 14, 7, 8), key(18, 22, 13, 14)
out["second_person_sg_18_9_24"] = {"%d:%d" % x: sum(1 for t in R.skeleton(rp[x]).split() if t in (k_sou, k_soi)) for x in W8 if x[0] == 18 and x[1] >= 9 and any(t in (k_sou, k_soi) for t in R.skeleton(rp[x]).split())}
# legein pattern (the validator's C2 set) over W8
out["legein_pattern_W8"] = ["%d:%d" % x for x in W8 if any(w.startswith(("λεγοντ", "λεγουσ")) or w == "λεγων" for w in R.skeleton(rp[x]).split())]
# hemon after theo- in 19:1-19:8
out["hemon_19_1_8"] = hits(key(19, 1, 23, 24), [(19, v) for v in range(1, 9)])
json.dump(out, open("m_w8.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)

# first-person verbs of seeing/hearing in 18:2-18:24 (keys from RP 18:1 token 2 and 18:4 token 1)
k_eidon, k_ekousa = key(18, 1, 2, 3), key(18, 4, 1, 2)
out["first_person_see_hear_18_2_24"] = ["%d:%d" % x for x in W8 if x[0] == 18 and x[1] >= 2 and any(t in (k_eidon, k_ekousa) for t in R.skeleton(rp[x]).split())]
out["kai_legei_moi_grapson_book"] = hits(key(19, 9, 0, 4), order)
out["houtoi_hoi_logoi_book"] = hits(key(19, 9, 17, 20), order)
out["hora_me_syndoulos_sou_eimi_book"] = hits(key(19, 10, 11, 16), order)
out["aggel_stem_22_8_9"] = ["%d:%d" % x for x in [(22, 8), (22, 9)] if any(t.startswith(R.skeleton(rp[(17, 1)].split()[6])[:5]) for t in R.skeleton(rp[x]).split())]
out["kai_legei_moi_book"] = hits(key(17, 15, 0, 3), order)
json.dump(out, open("m_w8.json", "w", encoding="utf-8", newline=chr(10)), ensure_ascii=False, indent=1)

out["grapson_book"] = hits(key(19, 9, 3, 4), order)
st_kath = R.skeleton(rp[(17, 3)].split()[10])[:6]; st_thron = R.skeleton(rp[(19, 5)].split()[4])[:4]
out["kath_and_thron_stems_in_21_5"] = [any(t.startswith(st_kath) for t in R.skeleton(rp[(21, 5)]).split()), any(t.startswith(st_thron) for t in R.skeleton(rp[(21, 5)]).split())]
web = W["web"]; LQ, RQ = chr(0x201C), chr(0x201D)
out["web_dq_18_4_to_18_21"] = {"%d:%d" % (18, v): [web[(18, v)].count(LQ), web[(18, v)].count(RQ)] for v in range(4, 22) if web[(18, v)].count(LQ) or web[(18, v)].count(RQ)}
out["web_dq_19_5_to_19_9"] = {"%d:%d" % (19, v): [web[(19, v)].count(LQ), web[(19, v)].count(RQ), web[(19, v)].rstrip().endswith(RQ)] for v in range(5, 10)}
json.dump(out, open("m_w8.json", "w", encoding="utf-8", newline=chr(10)), ensure_ascii=False, indent=1)
print(json.dumps({k: out[k] for k in list(out)[-4:]}, ensure_ascii=False))
