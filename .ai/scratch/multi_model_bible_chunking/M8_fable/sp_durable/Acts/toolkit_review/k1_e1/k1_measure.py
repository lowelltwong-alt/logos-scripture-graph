"""K1 sections 1, 2 and 5: re-measure TOOLKIT.md's Book facts .. DEVICE SPINE, Data files and Encoding notes
against the pinned Acts bytes. Read-only on pinned files; writes only OUT\\k1_measured.json; prints compact lines."""
import importlib.util, json, os, re, sys, unicodedata, collections

OUT = os.path.dirname(os.path.abspath(__file__))
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
A = os.path.join(SP, "Acts")

spec = importlib.util.spec_from_file_location("acts_lib", os.path.join(A, "tools", "acts_lib.py"))
L = importlib.util.module_from_spec(spec)
sys.modules["acts_lib"] = L
spec.loader.exec_module(L)
SK = getattr(L, "skeleton", None)
SKSRC = "acts_lib.skeleton"
if SK is None:
    SK = sys.modules["greek_lib"].skeleton
    SKSRC = "greek_lib.skeleton via acts_lib's sys.modules binding"


def sk(s):
    return " ".join(SK(s).split())


def j(n):
    with open(os.path.join(A, n), encoding="utf-8") as f:
        return json.load(f)


def raw(n):
    with open(os.path.join(A, n), encoding="utf-8", newline="") as f:
        return f.read()


def tsv(n):
    d, bad = {}, 0
    for line in raw(n).split("\n"):
        if not line:
            continue
        m = re.match(r"^Acts\.(\d+)\.(\d+)\t(.*)$", line)
        if not m:
            bad += 1
            continue
        d[(int(m.group(1)), int(m.group(2)))] = m.group(3)
    return d, bad


def R(t):
    return "Acts.%d.%d" % t


def K(r):
    _, c, v = r.split(".")
    return (int(c), int(v))


claims = []


def C(cid, line, written, measured, note=""):
    ok = [str(x) for x in written] == [str(x) for x in measured]
    claims.append({"id": cid, "line": line, "written": [str(x) for x in written],
                   "measured": [str(x) for x in measured], "ok": ok, "note": note, "script": "k1_measure.py"})
    print(("OK  " if ok else "DIFF") + " %s L%d written=%s measured=%s %s" % (cid, line, written, measured, note))


rp, rpbad = tsv("Acts_rp.txt")
sbl, sblbad = tsv("Acts_sbl.txt")
webtxt = raw("Acts_web_clean.txt")
weblines = webtxt.split("\n")
if weblines and weblines[-1] == "":
    weblines = weblines[:-1]
inv = j("verse_inventory.json")
vc = j("web_greek_verse_check.json")
om = j("web_greek_offset_map.json")
pm = j("pmarks_Acts.json")
dev = j("acts_device_inventory.json")
plan = j("strategy_plan_Acts.json")
stage = j("acts_stage_report.json")
print("skeleton source:", SKSRC, "| format-bad lines rp/sbl:", rpbad, sblbad)

# ---- WEB extract parse
ch = 0
web_verses, web_empty, classes = set(), [], collections.Counter()
web_count, web_last = collections.Counter(), collections.Counter()
prev_line_before_empty = {}
for i, s in enumerate(weblines):
    m = re.match(r"^===== ACTS (\d+) =====$", s)
    if m:
        ch = int(m.group(1)); classes["banner"] += 1; continue
    m = re.match(r"^\[v\] (\d+)( (.*))?$", s)
    if m:
        classes["v"] += 1
        v = int(m.group(1))
        web_last[ch] = max(web_last[ch], v)
        if s == "[v] %d [fn]" % v:
            web_empty.append((ch, v)); prev_line_before_empty[(ch, v)] = weblines[i - 1]
        else:
            web_verses.add((ch, v)); web_count[ch] += 1
        continue
    if s == "¶":
        classes["pil_bare"] += 1
    elif s.startswith("¶"):
        classes["pil_text"] += 1
    elif s.startswith(" |q1"):
        classes["q1"] += 1
    elif s.startswith(" |q2"):
        classes["q2"] += 1
    elif s == "":
        classes["blank"] += 1
    else:
        classes["other"] += 1
print("WEB classes", dict(classes), "lines", len(weblines), "sum", sum(classes.values()))

# ---- Book facts L20
C("BF.web_total", 20, [1004, 28], [inv["total_verses"], len(inv["chapters"])], "verse_inventory; WEB extract non-empty [v]=%d, acts_lib.TOTAL_VERSES=%d, len(WEB_VERSES)=%d" % (len(web_verses), L.TOTAL_VERSES, len(L.WEB_VERSES)))
C("BF.rp_sbl_totals", 20, [1005, 1002], [len(rp), len(sbl)], "vc sums rp=%d sbl=%d web=%d" % tuple(sum(p[k] for p in vc["per_chapter"].values()) for k in ("rp", "sbl", "web")))
C("BF.rp_adds", 20, ["Acts.24.7"], sorted(R(x) for x in set(rp) - web_verses))
C("BF.sbl_lacks", 20, ["Acts.19.41", "Acts.24.7", "Acts.28.29"], sorted((R(x) for x in set(rp) - set(sbl)), key=K))
C("BF.web_eq_LWEB", 20, [True], [web_verses == set(L.WEB_VERSES)])
cnt = {int(c): n for c, n in inv["chapters"].items()}
srt = sorted(cnt.items(), key=lambda kv: -kv[1])
C("BF.longest", 20, [7, 60, 13, 52], [srt[0][0], srt[0][1], srt[1][0], srt[1][1]])
C("BF.shortest", 20, [6, 15], [min(cnt, key=cnt.get), min(cnt.values())], "ties at min: %d" % sum(1 for x in cnt.values() if x == min(cnt.values())))
C("BF.inv_eq_webextract", 20, [True], [cnt == dict(web_count)])

# ---- Numbering L24..32
kinds = collections.Counter(z["kind"] for z in om["zones"])
C("NUM.map_flags", 24, [False, True], [om["identity_throughout"], om["ref_offset_zero_throughout"]])
C("NUM.zones", 24, [9, 5, 0], [len(om["zones"]), len(kinds), sorted(set(z["offset"] for z in om["zones"]))[0] if len(set(z["offset"] for z in om["zones"])) == 1 else "mixed"])
zk = {k: sorted((z["ref"] for z in om["zones"] if z["kind"] == k), key=K) for k in kinds}
C("NUM.zone_kinds", 24, [3, 2, 1, 2, 1], [len(zk.get(k, [])) for k in ("web_empty_marker", "absent_in_sbl", "rp_separate_file_only", "rp_alternate_file_differs", "sbl_renumbered")], json.dumps(zk))
un = sorted(set(z["ref"] for z in om["zones"]), key=K)
C("NUM.parted_faces", 24, [7], [len(un)], ",".join(un))
TOOLKIT = raw(os.path.join("tools", "TOOLKIT.md")).split("\n")
q = re.search(r'verbatim: "(.*)"$', TOOLKIT[23])
C("NUM.obligation_verbatim", 24, [True], [bool(q) and q.group(1) == om["obligation_on_consumers"]])
C("NUM.web_is_rp_ref", 25, [1004], [sum(1 for x in web_verses if x in rp)], "pmarks numbering: " + pm["numbering"][:150])
C("NUM.spaces", 25, ["web,rp,sbl"], [",".join(L.SPACES)])
C("NUM.empty_lines", 26, ["[v] 37 [fn]", "[v] 34 [fn]", "[v] 7 [fn]"], ["[v] %d [fn]" % v for c, v in web_empty], ",".join(R(x) for x in web_empty))
C("NUM.none_prints", 26, ["Acts.8.37", "Acts.15.34"], pm["none_prints_verses"], "dev printed_by_none=%s; rp has 8:37/15:34: %s/%s; sbl: %s/%s" % (dev["totals"]["printed_by_none"], (8, 37) in rp, (15, 34) in rp, (8, 37) in sbl, (15, 34) in sbl))
C("NUM.rp_sep_note", 27, [True], ["ACT.csv" in pm["rp_separate_file"]["note"] and "not 24:7" in pm["rp_separate_file"]["note"]], pm["rp_separate_file"]["note"][:160])
C("NUM.rp_sep_24_7", 27, [True, False, False], [(24, 7) in rp, (24, 7) in web_verses, (24, 7) in sbl])
C("NUM.rp_differs", 28, ["Acts.24.6", "Acts.24.8", 2], pm["rp_separate_file"]["differing_verses"] + [pm["tally"]["rp_separate_differs"]])
w1941, s1940, w1940 = len(rp[(19, 41)].split()), len(sbl[(19, 40)].split()), len(rp[(19, 40)].split())
C("NUM.19_41_words", 29, [6, 27, 20], [w1941, s1940, w1940], "pmarks: " + json.dumps(pm["sbl_renumbered"]["Acts.19.41"]))
C("NUM.19_41_skel", 29, [True, False], [sk(sbl[(19, 40)]).endswith(sk(rp[(19, 41)])), sk(rp[(19, 40)] + " " + rp[(19, 41)]) == sk(sbl[(19, 40)])])
C("NUM.28_29", 30, [True, True, False, True], [(28, 29) in web_verses, (28, 29) in rp, (28, 29) in sbl, "Acts.24.7" in pm["sbl_absent_verses"] and "Acts.28.29" in pm["sbl_absent_verses"]])
diffch = sorted(c for c in cnt if L.VERSE_COUNT[c] != L.LAST_VERSE[c])
C("NUM.count_vs_last", 31, [8, 39, 40, 15, 40, 41, 24, 26, 27], sum(([c, L.VERSE_COUNT[c], L.LAST_VERSE[c]] for c in diffch), []), "web extract max [v]: " + str({c: web_last[c] for c in diffch}))
div = sorted(int(c) for c, p in vc["per_chapter"].items() if len({p["web"], p["rp"], p["sbl"]}) > 1)
C("NUM.divergent", 32, [19, 24, 28, 5], div + [len(vc["verses_not_in_all_three"])], "file=%s nia=%s" % (vc["divergent_chapters"], [x["ref"] for x in vc["verses_not_in_all_three"]]))
allv = web_verses | set(rp) | set(sbl) | set(web_empty)
nia = sorted((x for x in allv if not (x in web_verses and x in rp and x in sbl)), key=lambda t: t)
C("NUM.nia_measured", 32, ["Acts.8.37", "Acts.15.34", "Acts.19.41", "Acts.24.7", "Acts.28.29"], [R(x) for x in nia])
C("NUM.xwalk_flags", 32, ["Acts.8.37", "Acts.15.34", "Acts.24.6", "Acts.24.7", "Acts.24.8"], [x["ref"] for x in vc["crosswalk_flags"]])

# ---- Witnesses L36..40
C("WIT.rp", 36, [1005, 18684], [len(rp), sum(len(t.split()) for t in rp.values())])
C("WIT.sbl", 36, [1002, 18412], [len(sbl), sum(len(t.split()) for t in sbl.values())])
dif = []
for key, st in sbl.items():
    rt = rp[key] + (" " + rp[(19, 41)] if key == (19, 40) else "")
    if sk(rt) != sk(st):
        dif.append(key)
C("WIT.rp_sbl_diff", 37, [689, 1002], [len(dif), len(sbl)], "equals pmarks list: %s" % (sorted(R(x) for x in dif) == sorted(pm["rp_sbl_differences"])))
signs = {c: sum(t.count(c) for t in sbl.values()) for c in "\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05"}
sv = sorted(k for k, t in sbl.items() if any(c in t for c in signs))
C("WIT.signs", 38, [1323, 677, 840, 5, 239, 239], [sum(signs.values()), len(sv)] + [signs[c] for c in "\u2e00\u2e01\u2e02\u2e03"], "2E04/2E05=%d/%d; equals pmarks sites: %s" % (signs["\u2e04"], signs["\u2e05"], [R(x) for x in sv] == list(pm["sbl_variant_sites"].keys())))
sh = dev["totals"]["sbl_hits_with_a_sign_inside_the_span"]
C("WIT.dev_sign_pairs", 38, [15, 27], [sh.get("formula_verse_pairs"), [v for k, v in sh.items() if k != "formula_verse_pairs"][0]], "file's own count: " + json.dumps(sh)[:200])
files3 = {"rp": raw("Acts_rp.txt"), "sbl": raw("Acts_sbl.txt"), "web": webtxt}
C("WIT.dbl_brackets", 39, [0], [sum(t.count("\u27e6") + t.count("\u27e7") for t in files3.values())])
heb = sum(1 for t in files3.values() for c in t if "\u0590" <= c <= "\u05ff" or "\ufb1d" <= c <= "\ufb4f")
C("WIT.hebrew", 40, [0], [heb])

# ---- Fabrication classes L47..77
def allkeys(o, acc):
    if isinstance(o, dict):
        for k, v in o.items():
            acc.append(k); allkeys(v, acc)
    elif isinstance(o, list):
        for v in o:
            allkeys(v, acc)
    return acc
hk = [k for k in allkeys(pm, []) if re.search(r"(?i)samekh|setum|petuh|petuch|ketiv|kethiv|qere|paseq|punct|special|selah|^pe$|_pe_|^pe_", k)]
C("FAB.heb_keys", 48, [0], [len(hk)], str(hk[:5]))
C("FAB.selah_web", 49, [0], [webtxt.lower().count("selah")])
C("FAB.sela_greek", 49, [0, 0], [files3["rp"].lower().count("σελα"), files3["sbl"].lower().count("σελα")], "skeleton-level: rp=%d sbl=%d" % (sum(sk(t).count("σελα") for t in rp.values()), sum(sk(t).count("σελα") for t in sbl.values())))
C("FAB.ch29_v0", 54, [28, 0], [max(c for c, v in allv), sum(1 for c, v in allv if v == 0)])
C("FAB.rp_marks", 77, [0, 0, 0, 0], [sum(files3["rp"].count(c) for c in "\u2e00\u2e01\u2e02\u2e03\u2e04\u2e05"), files3["rp"].count("\u27e6") + files3["rp"].count("\u27e7"), files3["rp"].count("\u037e"), files3["rp"].count("\u00b6")])

# ---- Disclosure inventories L82..86
rps, rpm = pm["rp_paragraph_starts"], pm["rp_paragraph_midverse"]
C("DIS.rp_starts", 82, [100, 10], [len(rps), len(rpm)], "mid=%s; 24:10 start: %s" % (",".join(k.split(".", 1)[1] for k in rpm), "Acts.24.10" in rps))
wps, wpm = pm["web_paragraph_starts"], pm["web_paragraph_midverse"]
C("DIS.web_starts", 82, [271, 22, 22, 81], [len(wps), len(wpm), len(set(wpm)), len(set(rps) & set(wps))], "tally agree=%d" % pm["tally"]["rp_and_web_agree_on_start"])
C("DIS.web_start_8_37", 82, [True, "¶"], ["Acts.8.37" in wps, prev_line_before_empty.get((8, 37))])
C("DIS.counts", 83, [677, 689], [len(pm["sbl_variant_sites"]), len(pm["rp_sbl_differences"])])
C("DIS.zone_counts", 85, [3, 2, 2, 1, 1, 2], [len(pm["web_empty_verse_markers"]), len(pm["none_prints_verses"]), len(pm["sbl_absent_verses"]), len(pm["sbl_renumbered"]), len(pm["rp_separate_file"]["merged_verses"]), len(pm["rp_separate_file"]["differing_verses"])])
fnv = pm["web_footnote_verses"]
emp = [r for r in fnv if K(r) in set(web_empty)]
C("DIS.fn", 86, [60, 62, 3, 57], [len(fnv), sum(fnv.values()), len(emp), len(fnv) - len(emp)], "[fn] in extract=%d" % webtxt.count("[fn]"))

# ---- DEVICE SPINE L90..93
fams = collections.Counter(f["family"] for f in dev["formulae"].values())
C("DEV.formulae", 90, [85, 14], [len(dev["formulae"]), len(fams)])
order = ["citation", "citation_control", "growth_notice", "growth_notice_control", "narrative_transition", "narrative_transition_control", "romans_control", "speech_address", "speech_address_control", "spirit_witness", "spirit_witness_control", "summary_notice", "vision_angel", "vision_angel_control"]
C("DEV.families", 90, [8, 3, 1, 2, 6, 6, 22, 8, 3, 8, 5, 8, 3, 2], [fams.get(f, "absent") for f in order], "extra=%s" % sorted(set(fams) - set(order)))
pc = dev["position_census"]
C("DEV.positions", 91, [36, 34, 66, 64, 37, 39], [pc["rp"]["after_punctuation"], pc["sbl"]["after_punctuation"], pc["rp"]["internal"], pc["sbl"]["internal"], pc["rp"]["verse_initial"], pc["sbl"]["verse_initial"]])
csc = dev["citation_sweep_constants"]
pairs = [k for k in csc if k.endswith("_PAIRS") and not k.endswith("_SBL_ONLY_PAIRS")]
paired = all((k[:-6] + "_SBL_ONLY_PAIRS") in csc for k in pairs)
cl = [k for k in csc if re.search(r"(?i)clean|candidate", k)]
C("DEV.csc", 92, [39, 10, True, 0], [len(csc), len(pairs), paired, len(csc.get("DEVICE_NO_ONSET", ["absent"]))], "clean/candidate keys=%s vals=%s" % (cl, [str(csc[k])[:80] for k in cl]))
C("DEV.reading_sa", 92, [83, 31, True], [len(dev["reading_candidates"]), len(dev["self_assertions"]), all(a.get("result") is True for a in dev["self_assertions"])], "produced_by=%s/%s/%s" % (dev["produced_by"]["execution_id"], dev["produced_by"]["model"], dev["produced_by"]["grader_role"]))
we = dev["we_section_overlay"]
def span_count(r):
    m = re.match(r"Acts\.(\d+)\.(\d+)-(?:(\d+)\.)?(\d+)$", r)
    c1, v1, c2, v2 = int(m.group(1)), int(m.group(2)), int(m.group(3) or m.group(1)), int(m.group(4))
    return sum(1 for (c, v) in web_verses if (c, v) >= (c1, v1) and (c, v) <= (c2, v2))
C("DEV.we", 93, [4, "Acts.16.10-17", 8, "Acts.20.5-15", 11, "Acts.21.1-18", 18, "Acts.27.1-28.16", 60], [len(we)] + sum(([w["range"], w["verses"]] for w in we), []), "recount=%s" % [span_count(w["range"]) for w in we])
hu = dev["how_these_are_used"]
tk_lines = [s[2:] for s in TOOLKIT[95:107]]
C("DEV.howto", 95, [12, 3, True], [len(hu), sum(1 for s in hu if "hypothesis" in s), tk_lines == hu], "mismatch idx=%s" % [i for i in range(min(len(hu), len(tk_lines))) if hu[i] != tk_lines[i]])
C("DEV.fable", 204, [5, 7, 20, 5], [len(plan["device_review_items"]), len(plan["zone_dispositions"]), len(plan["for_fable_end_review"]), len(dev["for_fable_end_review"])])

# ---- Data files L212..222 and encoding L282..291
nfc_rp = [R(k) for k, t in rp.items() if unicodedata.normalize("NFC", t) != t]
nfc_sbl = [R(k) for k, t in sbl.items() if unicodedata.normalize("NFC", t) != t]
c387 = [R(k) for k, t in sbl.items() if "\u0387" in t]
C("DF.rp_nfc", 212, [1005, 0, 0], [len(rp), len(nfc_rp), files3["rp"].count("\u00b6")])
C("DF.sbl_nfc", 213, [1002, 1, 1, "Acts.3.25"], [len(sbl), sum(t.count("\u0387") for t in sbl.values()), len(c387), ",".join(c387)], "non-NFC verses=%s; NFC(U+0387)=U+%04X" % (nfc_sbl, ord(unicodedata.normalize("NFC", "\u0387"))))
C("DF.web_lines", 215, [1432, 28, 1007, 3, 271, 22, 37, 39, 28], [len(weblines), classes["banner"], classes["v"], len(web_empty), classes["pil_bare"], classes["pil_text"], classes["q1"], classes["q2"], classes["blank"]], "other=%d sum=%d" % (classes["other"], sum(classes.values())))
C("DF.web_cont", 215, [98, 62, 199, 0], [dev["web_format"]["continuation_lines"], webtxt.count("[fn]"), webtxt.count("\u2019"), webtxt.count("'")], "q1+q2+pil_text=%d; U+2019 between letters=%d" % (classes["q1"] + classes["q2"] + classes["pil_text"], len(re.findall(r"(?<=\w)\u2019(?=\w)", webtxt))))
C("DF.inv_total", 220, [1004], [inv["total_verses"]], "numbering_face=%s" % inv["numbering_face"])
C("DF.stage", 217, [True, True], ["ACT.csv" in json.dumps(stage["sources"]), "ACT24.csv" in json.dumps(stage["sources"])], "stage web.total=%d rp=%d sbl=%d fn_sites=%d" % (stage["web"]["total_verses"], stage["rp"]["total_verses"], stage["sbl"]["total_verses"], stage["web"]["fn_sites"]))
C("ENC.semicolons", 282, [71, 0, 68, 0], [files3["rp"].count(";"), files3["rp"].count("\u037e"), files3["sbl"].count(";"), files3["sbl"].count("\u037e")])
# skeleton behaviours, on probe strings
probes = {
    "drops_marks": SK("ἄ") == "α" and SK("ῷ") == "ω",
    "casefold": SK("ΘΕΟΣ") == SK("θεος"),
    "final_sigma": SK("λόγος").endswith("σ") and "ς" not in SK("λόγος"),
    "elision_U+02BC": SK("δ\u02bcα") == "δα", "elision_U+2019": SK("δ\u2019α") == "δα",
    "elision_U+1FBD": SK("δ\u1fbdα") == "δα", "elision_U+1FBF": SK("δ\u1fbfα") == "δα", "elision_U+0027": SK("δ'α") == "δα",
    "U+037E_space": SK("α\u037eβ").split() == ["α", "β"], "sign_space": all(SK("α" + c + "β").split() == ["α", "β"] for c in "\u2e00\u2e01\u2e02\u2e03"),
    "comma_space": SK("α,β").split() == ["α", "β"], "U+0387_space": SK("α\u0387β").split() == ["α", "β"],
    "symbol_space": SK("α+β").split() == ["α", "β"], "nbsp_space": SK("α\u00a0β").split() == ["α", "β"],
    "sign_is_space_not_deleted": SK("α\u2e00β") != "αβ",
}
print("SKELETON probes:", {k: v for k, v in probes.items()})
C("ENC.skeleton", 287, [True], [all(probes.values())])
fails = [c["id"] for c in claims if not c["ok"]]
with open(os.path.join(OUT, "k1_measured.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump({"skeleton_source": SKSRC, "claims": claims, "fails": fails, "skeleton_probes": probes}, f, ensure_ascii=False, indent=1)
print("CLAIMS", len(claims), "FAILS", fails)
