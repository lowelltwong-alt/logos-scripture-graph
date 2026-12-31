"""Lane T3: measure pmarks_Acts.json (mirror) against pmarks_Rom.json's key set, and the Acts facts the brief names.
Run with python -B from OUT; imports the mirror acts_lib. Writes OUT/measure_pmarks.json."""
import json, os, sys
OUT = os.path.dirname(os.path.abspath(__file__))
MIR = os.path.join(OUT, "mirror", "M8", "sp_durable")
sys.path.insert(0, os.path.join(MIR, "Acts", "tools"))
import acts_lib as A  # noqa: E402

pa = json.load(open(os.path.join(MIR, "Acts", "pmarks_Acts.json"), encoding="utf-8"))
pr = json.load(open(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\pmarks_Rom.json", encoding="utf-8"))


def shape(v):
    if isinstance(v, dict):
        ks = list(v)
        return {"type": "dict", "n": len(v), "first_keys": ks[:3],
                "first_val": (v[ks[0]] if ks and not isinstance(v[ks[0]], (dict, list)) else
                              (str(v[ks[0]])[:160] if ks else None))}
    if isinstance(v, list):
        return {"type": "list", "n": len(v), "first": str(v[:3])[:160]}
    return {"type": type(v).__name__, "val": str(v)[:220]}


k = lambda r: tuple(int(x) for x in r.split(".")[1:])
res = {"acts_keys": {kk: shape(vv) for kk, vv in pa.items()},
       "rom_keys_missing_in_acts": sorted(set(pr) - set(pa)),
       "acts_keys_not_in_rom": sorted(set(pa) - set(pr))}
rps = set(pa.get("rp_paragraph_starts", []))
rpm = pa.get("rp_paragraph_midverse", [])
wps = set(pa.get("web_paragraph_starts", []))
wpm = pa.get("web_paragraph_midverse", [])
sbl = pa.get("sbl_variant_sites", {})
fn = pa.get("web_footnote_verses", [])
diff = pa.get("rp_sbl_differences", {})
res["facts"] = {
    "chapters": len(A.VERSE_COUNT), "web": len(A.WEB_VERSES), "rp": len(A.RP_VERSES), "sbl": len(A.SBL_VERSES),
    "rp_minus_web": sorted(A.RP_VERSES - A.WEB_VERSES), "web_minus_sbl": sorted(A.WEB_VERSES - A.SBL_VERSES),
    "sbl_minus_rp": sorted(A.SBL_VERSES - A.RP_VERSES),
    "count_ne_last": {c: (A.VERSE_COUNT[c], A.LAST_VERSE[c]) for c in A.VERSE_COUNT if A.VERSE_COUNT[c] != A.LAST_VERSE[c]},
    "rp_starts": len(rps), "rp_midverse": (len(rpm), sorted(rpm, key=k) if isinstance(rpm, list) else sorted(rpm, key=k)),
    "rp_mid_also_start": sorted([x for x in rpm if x in rps], key=k),
    "rp_mid_next_is_start": sorted([x for x in rpm if "Acts.%d.%d" % (k(x)[0], k(x)[1] + 1) in rps], key=k),
    "web_starts": len(wps), "web_midverse": len(wpm),
    "web_starts_off_web_face": sorted([x for x in wps if k(x) not in A.WEB_VERSES], key=k),
    "web_mid_off_face": sorted([x for x in wpm if k(x) not in A.WEB_VERSES], key=k),
    "rp_starts_off_rp_face": sorted([x for x in rps if k(x) not in A.RP_VERSES], key=k),
    "rp_keys_not_web": sorted([x for x in list(rps) + list(rpm) if k(x) not in A.WEB_VERSES], key=k),
    "sbl_sites": len(sbl), "sbl_sites_not_sbl_face": sorted([x for x in sbl if not A.sbl_prints(*k(x))], key=k),
    "sbl_site_1940_1941": {x: sbl.get(x) for x in ("Acts.19.40", "Acts.19.41")},
    "differences": len(diff), "diff_keys_sample": sorted(diff, key=k)[:3],
    "diff_has_1940": "Acts.19.40" in diff, "diff_has_247": "Acts.24.7" in diff, "diff_has_2829": "Acts.28.29" in diff,
    "footnotes": len(fn), "footnote_empty": sorted([x for x in fn if k(x) in A.WEB_EMPTY], key=k),
    "rp_web_agree": len(rps & wps),
    "rp_midverse_raw": rpm if not isinstance(rpm, list) else None,
}
# WEB footnote verses: is there any K/Q word on those lines of Acts_web_clean.txt?
import re
KQ = re.compile(r"\bketi[bv]\b|\bqere\b|\bK/Q\b", re.I)
web = open(os.path.join(MIR, "Acts", "Acts_web_clean.txt"), encoding="utf-8").read()
res["facts"]["kq_words_in_web_clean"] = len(KQ.findall(web))
res["facts"]["fn_markers_in_web_clean"] = web.count("[fn]")
for name in ("Acts_rp.txt", "Acts_sbl.txt"):
    t = open(os.path.join(MIR, "Acts", name), encoding="utf-8").read()
    res["facts"]["kq_words_" + name] = len(KQ.findall(t))
    res["facts"]["pilcrow_" + name] = t.count("\u00b6")
for kk in ("web_paragraph_note", "sbl_variant_note", "doxology_note", "rp_paragraph_note", "rp_midverse_note"):
    if kk in pa:
        res.setdefault("notes", {})[kk] = pa[kk]
json.dump(res, open(os.path.join(OUT, "measure_pmarks.json"), "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False)[:9000])
