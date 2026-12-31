"""Lane T1 measurement pass over the mirror (read-only). Writes OUT/measure.json; prints a compact summary."""
import json, re, sys, unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T1")
AT = OUT / "mirror" / "M8" / "sp_durable" / "Acts" / "tools"
BOOK = AT.parent
SP_REAL = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
sys.path.insert(0, str(AT))
import acts_lib as L  # noqa: E402

M = {}
inv = json.loads((BOOK / "acts_device_inventory.json").read_text(encoding="utf-8"))
M["inv_top"] = sorted(inv)
csc = inv["citation_sweep_constants"]
M["csc_keys"] = {k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in csc.items()}
for k in ("face", "DEVICE_NO_ONSET_statement", "claim_arm_candidates_measured_clean", "romans_key_crosswalk",
          "consumer_keys_absent_in_acts"):
    M[k] = csc.get(k, inv.get(k))
M["claim_arm_evidence"] = csc.get("claim_arm_evidence")
M["pairs"] = {k: sorted(tuple(p) for p in v) for k, v in csc.items() if k.endswith("_PAIRS") or k == "DEVICE_NO_ONSET"}
rinv = json.loads((SP_REAL / "Rom" / "rom_device_inventory.json").read_text(encoding="utf-8"))
M["rom_csc_keys"] = sorted(rinv["citation_sweep_constants"])

pm = L.load_pmarks()
M["pm_keys"] = {k: (type(v).__name__, len(v) if hasattr(v, "__len__") else v) for k, v in pm.items()}
M["pm_sbl_renumbered"] = pm["sbl_renumbered"]
M["pm_rp_separate_file"] = pm["rp_separate_file"]
FN = sorted(tuple(int(x) for x in k.split(".")[1:]) for k in pm["web_footnote_verses"])
M["fn_verses"] = FN
DIFFS = {tuple(int(x) for x in k.split(".")[1:]) for k in pm["rp_sbl_differences"]}
om = json.loads((BOOK / "web_greek_offset_map.json").read_text(encoding="utf-8"))
M["omap"] = {k: v for k, v in om.items() if k != "zones"}
M["zones"] = om["zones"]

W = L.load_witnesses()
RP, SBL, WEB = W["rp"], W["sbl"], W["web"]
col = L.collate
SIG = re.compile("[%s]" % re.escape(L.SIGLA))


def first3(t):
    return " ".join(t.split()[:3]).rstrip(",.;·")


def tier_fixture(p):
    rp, sb = RP[p], SBL[p]
    sw = sb.split(" ")
    k = next((i for i, w in enumerate(sw) if SIG.search(w)), None)
    if k is None:
        return None
    rw = rp.split()
    RP_Q = " ".join(rw[k:k + 3]).rstrip(",.;·")
    SBL_Q = " ".join(sw[k:k + 2]).rstrip(",.;·")
    SIG_Q = " ".join(sw[k:k + 4]).rstrip(",.;·")
    NOSIG_Q = SIG.sub("", SIG_Q)
    NFD_Q = unicodedata.normalize("NFD", RP_Q)
    ACC_Q = unicodedata.normalize("NFC", "".join(ch for ch in NFD_Q if ch not in "\u0300\u0301\u0342"))
    SKEL_Q = unicodedata.normalize("NFC", "".join(ch for ch in NFD_Q if not unicodedata.combining(ch)))
    w = RP_Q.split(" ")
    if len(w) < 3 or len(w[2]) < 2 or len(w[1]) < 2:
        return None
    CUT_END = " ".join(w[:2] + [w[2][:-1]])
    CUT_START = w[1][1:] + " " + w[2]
    ROOT_IN = max(w, key=len)[1:-1]
    got = [col(RP_Q, rp), col(RP_Q, sb), col(SBL_Q, sb), col(SBL_Q, rp), col(SIG_Q, sb), col(NOSIG_Q, sb),
           col(NFD_Q, rp), col(ACC_Q, rp), col(SKEL_Q, rp), col(CUT_END, rp), col(CUT_START, rp), col(ROOT_IN, rp)]
    return got, dict(RP_Q=RP_Q, SBL_Q=SBL_Q, SIG_Q=SIG_Q, k=k)


WANT = ["byte", "none", "byte", "none", "byte", "skeleton", "nfc", "accent_stripped", "skeleton", "none", "none", "none"]
r119 = tier_fixture((1, 19))
M["tier_1_19"] = r119
M["1_19_in_diffs"] = (1, 19) in DIFFS
cands = []
for p in sorted(DIFFS):
    if p not in SBL:
        continue
    r = tier_fixture(p)
    if r and r[0] == WANT:
        cands.append(p)
M["tier_candidates"] = cands[:15]
M["tier_candidate_count"] = len(cands)
# differing-verse fixtures (Romans used 10:17 and 11:2)
def diff_ok(a):
    if a not in SBL:
        return None
    rpd, sbd = first3(RP[a]), first3(SBL[a])
    return [col(rpd, RP[a]), col(rpd, SBL[a]), col(sbd, SBL[a]), col(sbd, RP[a])]
M["diff_10_17"] = diff_ok((10, 17)), (10, 17) in DIFFS
M["diff_11_2"] = diff_ok((11, 2)), (11, 2) in DIFFS
dc = [p for p in sorted(DIFFS) if diff_ok(p) == ["byte", "skeleton", "byte", "skeleton"]]
M["diff_candidates"] = dc[:12]
# Semitic words in Greek letters
M["rp_1_19_words"] = [w for w in RP[(1, 19)].split() if "κελδαμ" in L.strip_accents(w).lower() or "κελδαμ" in w]
M["sbl_1_19_words"] = [w for w in SBL[(1, 19)].split() if "κελδαμ" in L.strip_accents(w).lower()]
M["web_1_19"] = WEB[(1, 19)]
for p, stem in (((9, 36), "ταβιθ"), ((9, 40), "ταβιθ"), ((13, 6), "βαριησου"), ((4, 36), "βαρναβ"), ((1, 23), "βαρσαββ")):
    M["semitic_%d_%d" % p] = [w for w in RP[p].split() if stem in L.strip_accents(w).lower()]
# zone texts
M["rp_24_7"] = RP[(24, 7)]
M["rp_24_6"], M["rp_24_8"] = RP[(24, 6)], RP[(24, 8)]
M["rp_19_41"] = RP[(19, 41)]
M["sbl_19_40"] = SBL[(19, 40)]
M["rp_19_40"] = RP[(19, 40)]
M["rp_28_29"] = RP[(28, 29)]
M["rp_8_36_web_8_36"] = (first3(RP[(8, 36)]), WEB[(8, 36)][:80])
M["web_raw_markers"] = [ln for ln in (BOOK / "Acts_web_clean.txt").read_text(encoding="utf-8").split("\n") if "[fn]" in ln and re.match(r"^\[v\] \d+ \[fn\]$", ln)]
M["hebrew_chars"] = sum(1 for t in list(RP.values()) + list(SBL.values()) + list(WEB.values()) for ch in t if "\u0590" <= ch <= "\u05ff")
M["double_brackets"] = sum(t.count("\u27e6") + t.count("\u27e7") for t in list(RP.values()) + list(SBL.values()) + list(WEB.values()))
M["parens_sbl"] = [p for p, t in SBL.items() if "(" in t]
M["parens_rp"] = [p for p, t in RP.items() if "(" in t]
M["counts"] = (len(L.WEB_VERSES), len(L.RP_VERSES), len(L.SBL_VERSES), len(L.VERSE_COUNT))
M["acts_lib_names"] = sorted(n for n in dir(L) if not n.startswith("__"))
# WEB fixtures for check_web_quotes and the footnote WARN
PLAIN_P = next(p for p in sorted(WEB) if not re.search("[‘’“”]|\\[fn\\]", WEB[p]))
APOS_P = next(p for p in sorted(WEB) if "’" in WEB[p] and not re.search("[“”]|\\[fn\\]", WEB[p]))
FN_P = next((p for p in FN if WEB.get(p, "").find("[fn]") > 40), None)
M["web_fixtures"] = {"PLAIN_P": PLAIN_P, "APOS_P": APOS_P, "FN_P": FN_P}
(OUT / "measure.json").write_bytes((json.dumps(M, ensure_ascii=False, indent=1, default=list) + "\n").encode("utf-8"))
S = dict(M)
S.pop("pairs"); S.pop("acts_lib_names"); S.pop("claim_arm_evidence"); S.pop("zones"); S.pop("fn_verses")
print(json.dumps(S, ensure_ascii=False, default=list)[:9000])
