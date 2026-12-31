"""Lane T3: measure the Acts facts the port's docstrings and test state (mirror data only). Writes OUT/measure_fixtures.json."""
import json, os, re, sys, unicodedata
OUT = os.path.dirname(os.path.abspath(__file__))
MIR = os.path.join(OUT, "mirror", "M8", "sp_durable")
sys.path.insert(0, os.path.join(MIR, "Acts", "tools"))
import acts_lib as A  # noqa: E402

pm = A.load_pmarks()
RPV, SBLV = A._read_tsv("Acts_rp.txt"), A._read_tsv("Acts_sbl.txt")
rp_j = " ".join(RPV[k] for k in sorted(RPV))
sbl_j = " ".join(SBLV[k] for k in sorted(SBLV))
k = lambda r: tuple(int(x) for x in r.split(".")[1:])
res = {}
res["u037e"] = sorted("%s %d:%d" % (n, *kk) for n, vs in (("rp", RPV), ("sbl", SBLV)) for kk, t in vs.items() if ";" in t)
res["non_nfc"] = sorted("%s %d:%d" % (n, *kk) for n, vs in (("rp", RPV), ("sbl", SBLV)) for kk, t in vs.items() if A.nfc(t) != t)
res["web_starts_8_36_38"] = {r: (r in pm["web_paragraph_starts"]) for r in ("Acts.8.36", "Acts.8.37", "Acts.8.38")}
res["rp_starts_near_zones"] = {r: (r in pm["rp_paragraph_starts"]) for r in
                               ("Acts.8.38", "Acts.15.35", "Acts.24.6", "Acts.24.7", "Acts.24.8", "Acts.28.29", "Acts.28.30", "Acts.19.41", "Acts.20.1")}
rpm = pm["rp_paragraph_midverse"]
res["rp_mid_eq_web_mid"] = sorted(rpm) == sorted(set(pm["web_paragraph_midverse"]))
res["rp_mid_in_web_mid"] = sorted(r for r in rpm if r in pm["web_paragraph_midverse"])
res["rp_mid_prev_is_start"] = sorted(r for r in rpm if "Acts.%d.%d" % (k(r)[0], k(r)[1] - 1) in pm["rp_paragraph_starts"])
res["rp_mid_offset_inside"] = all(0 < off < len(RPV[k(r)]) for r, off in rpm.items())
res["web_mid_dupes"] = len(pm["web_paragraph_midverse"]) - len(set(pm["web_paragraph_midverse"]))
fnv = pm["web_footnote_verses"]
res["fn_values_not_1"] = {r: n for r, n in fnv.items() if n != 1}
res["fn_sum"] = sum(fnv.values())
web = open(os.path.join(MIR, "Acts", "Acts_web_clean.txt"), encoding="utf-8").read()
res["web_empty_lines"] = [l for l in web.splitlines() if l.endswith("[fn]") and l.startswith("[v] ") and len(l) < 14]
om = json.load(open(os.path.join(MIR, "Acts", "web_greek_offset_map.json"), encoding="utf-8"))
res["om_top"] = {kk: (vv if not isinstance(vv, (list, dict)) else type(vv).__name__) for kk, vv in om.items()}
res["om_zones"] = [{kk: z.get(kk) for kk in ("ref", "kind", "offset")} for z in om.get("zones", [])]
res["om_zone_keys"] = sorted({kk for z in om.get("zones", []) for kk in z})
# 24:7 RP run not in SBLGNT; 19:41 words inside SBLGNT 19:40
WORD = re.compile(r"[^\s,.;·:·()\[\]" + A.SIGLA + "]+")
w247 = WORD.findall(RPV[(24, 7)])
res["rp_24_7_words"] = len(w247)
res["rp_24_7_3gram_not_in_sbl"] = sum(1 for i in range(len(w247) - 2) if not A.bounded_in(" ".join(w247[i:i + 3]), sbl_j)
                                      and " ".join(w247[i:i + 3]) in RPV[(24, 7)])
w1941 = WORD.findall(RPV[(19, 41)])
res["rp_19_41_words"] = len(w1941)
res["rp_19_41_in_sbl_19_40"] = A.bounded_in(" ".join(w1941[-2:]), SBLV[(19, 40)])
s1940 = WORD.findall(SBLV[(19, 40)])
tail = s1940[-len(w1941):]
res["sbl_19_40_tail_2grams_not_in_rp"] = [i for i in range(len(tail) - 1)
                                          if not A.bounded_in(" ".join(tail[i:i + 2]), rp_j) and " ".join(tail[i:i + 2]) in SBLV[(19, 40)]]
res["sbl_19_40_tail_2grams_in_rp_1941"] = [i for i in range(len(tail) - 1) if A.bounded_in(" ".join(tail[i:i + 2]), RPV[(19, 41)])]
res["sbl_19_40_has_sign_in_tail"] = any(ch in A.SIGLA for ch in " ".join(tail))
res["diff_count"] = len(pm["rp_sbl_differences"])
res["zone_rp_starts_web_starts"] = {r: [t for t, s in (("RP", pm["rp_paragraph_starts"]), ("RPM", list(rpm)), ("WEB", pm["web_paragraph_starts"]), ("WEBM", pm["web_paragraph_midverse"]), ("SBL", list(pm["sbl_variant_sites"]))) if r in s]
                                    for r in ("Acts.8.36", "Acts.8.38", "Acts.15.33", "Acts.15.35", "Acts.19.39", "Acts.19.40", "Acts.19.41", "Acts.20.1", "Acts.24.5", "Acts.24.6", "Acts.24.8", "Acts.24.9", "Acts.28.28", "Acts.28.29", "Acts.28.30", "Acts.9.19", "Acts.9.20", "Acts.24.10", "Acts.24.11", "Acts.7.1", "Acts.7.2", "Acts.7.3")}
json.dump(res, open(os.path.join(OUT, "measure_fixtures.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False))
