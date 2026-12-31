"""K1 section 3 (Reconciled strategy vs plan and md) and section 6 provenance re-measures (the MEASURED-by-
measure_a2_acts.py statements and other MEASURED/EXTRACTED wording). Read-only on pinned files; writes OUT\\k1_strategy.json."""
import difflib, importlib.util, json, os, re, sys

OUT = os.path.dirname(os.path.abspath(__file__))
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
A = os.path.join(SP, "Acts")
spec = importlib.util.spec_from_file_location("acts_lib", os.path.join(A, "tools", "acts_lib.py"))
L = importlib.util.module_from_spec(spec); sys.modules["acts_lib"] = L; spec.loader.exec_module(L)
SK = L.skeleton


def sk(s):
    return SK(s).split()


def rd(n):
    with open(os.path.join(A, n), encoding="utf-8", newline="") as f:
        return f.read()


def tsv(n):
    d = {}
    for line in rd(n).split("\n"):
        m = re.match(r"^Acts\.(\d+)\.(\d+)\t(.*)$", line)
        if m:
            d[(int(m.group(1)), int(m.group(2)))] = m.group(3)
    return d


rp, sbl = tsv("Acts_rp.txt"), tsv("Acts_sbl.txt")
web = L.load_web_clean()
plan = json.loads(rd("strategy_plan_Acts.json"))
dev = json.loads(rd("acts_device_inventory.json"))
md = rd("book_strategy_Acts.md")
TK = rd(os.path.join("tools", "TOOLKIT.md")).split("\n")
claims = []


def C(cid, line, written, measured, note=""):
    ok = [str(x) for x in written] == [str(x) for x in measured]
    claims.append({"id": cid, "line": line, "written": [str(x) for x in written], "measured": [str(x) for x in measured], "ok": ok, "note": note, "script": "k1_strategy.py"})
    print(("OK  " if ok else "DIFF") + " %s L%d w=%s m=%s %s" % (cid, line, str(written)[:160], str(measured)[:160], note[:300]))


def cv(s):
    c, v = s.split(":")
    return (int(c), int(v))


def pref(r):  # plan ref -> (c,v)
    m = re.search(r"(\d+)\.(\d+)$", r) or re.search(r"(\d+):(\d+)$", r)
    return (int(m.group(1)), int(m.group(2)))


def count(a, b):
    return sum(1 for x in L.WEB_VERSES if a <= x <= b)


# ---- parents table L117-157 and parts L161-172
tkp = []
for i in range(116, 158):
    m = re.match(r"^\| (P\d\d) \| (\d+:\d+)-(\d+:\d+) \| (\d+) \| (.*) \|$", TK[i])
    if m:
        tkp.append((i + 1, m.group(1), cv(m.group(2)), cv(m.group(3)), int(m.group(4)), m.group(5)))
pp = [(p["id"], pref(p["start"]), pref(p["end"]), p["verses"], p["title"]) for p in plan["parents"]]
C("STR.parents_eq_plan", 117, [41, True], [len(tkp), [t[1:] for t in tkp] == pp], "first diff=%s" % next((str((a, b)) for a, b in zip([t[1:] for t in tkp], pp) if a != b), None))
bad = [(t[1], t[4], count(t[2], t[3])) for t in tkp if count(t[2], t[3]) != t[4]]
tile = all(tkp[k + 1][2] == min(x for x in L.WEB_VERSES if x > tkp[k][3]) for k in range(len(tkp) - 1)) and tkp[0][2] == (1, 1) and tkp[-1][3] == max(L.WEB_VERSES)
C("STR.parent_counts", 117, [0, True, 1004], [len(bad), tile, sum(t[4] for t in tkp)], "bad=%s" % bad)
tkw = []
for i in range(160, 173):
    m = re.match(r"^\| (W\d\d) \| (\d+:\d+)-(\d+:\d+) \| (\d+) \| ([P0-9, ]+) \| (.*) \|$", TK[i])
    if m:
        tkw.append((m.group(1), cv(m.group(2)), cv(m.group(3)), int(m.group(4)), [x.strip() for x in m.group(5).split(",")], [s.strip() for s in m.group(6).split(",")]))
pw = [(w["id"], pref(w["start"]), pref(w["end"]), w["verses"], w["parents"], w["internal_parent_seams"]) for w in plan["parts"]]
seamfmt = lambda s: s if isinstance(s, str) else "/".join(s)
pw2 = [(a, b, c, d, e, [seamfmt(s).replace("Acts.", "").replace(".", ":") for s in f]) for a, b, c, d, e, f in pw]
C("STR.parts_eq_plan", 161, [12, True], [len(tkw), tkw == pw2], "first diff=%s" % next((str((a, b)) for a, b in zip(tkw, pw2) if a != b), None))
pbyid = {t[1]: t for t in tkp}
wbad = [w[0] for w in tkw if count(w[1], w[2]) != w[3] or w[1] != pbyid[w[4][0]][2] or w[2] != pbyid[w[4][-1]][3]]
seambad = [w[0] for w in tkw if w[5] != ["%d:%d/%d:%d" % (pbyid[a][3] + pbyid[b][2]) for a, b in zip(w[4], w[4][1:])]]
C("STR.part_counts_seams", 161, [0, 0, 1004], [len(wbad), len(seambad), sum(w[3] for w in tkw)], "wbad=%s seambad=%s" % (wbad, seambad))
# md agreement: parent rows and part rows as printed in the md
mdp = re.findall(r"(P\d\d)\D{1,12}?(\d+:\d+)\s*[-\u2013]\s*(\d+:\d+)\D{1,12}?(\d+)\s*\|", md)
mdp_d = {}
for a, b, c, d in mdp:
    mdp_d.setdefault(a, (cv(b), cv(c), int(d)))
C("STR.md_parents", 117, [41, True], [len(mdp_d), all(mdp_d.get(t[1]) == (t[2], t[3], t[4]) for t in tkp)], "md mismatches=%s" % [t[1] for t in tkp if mdp_d.get(t[1]) != (t[2], t[3], t[4])][:6])
mdw = re.findall(r"(W\d\d)\D{1,12}?(\d+:\d+)\s*[-\u2013]\s*(\d+:\d+)\D{1,12}?(\d+)\s*\|", md)
mdw_d = {}
for a, b, c, d in mdw:
    mdw_d.setdefault(a, (cv(b), cv(c), int(d)))
C("STR.md_parts", 161, [12, True], [len(mdw_d), all(mdw_d.get(w[0]) == (w[1], w[2], w[3]) for w in tkw)], "md mismatches=%s" % [w[0] for w in tkw if mdw_d.get(w[0]) != (w[1], w[2], w[3])][:6])
# scrutiny targets L175-189, zone dispositions L192-198, cal L200, lens L202
st = [TK[i] for i in range(174, 189)]
sm = [s == "- **%s** (%s). %s" % (t["target"], t["section"], t["disposition"]) for s, t in zip(st, plan["scrutiny_targets"])]
C("STR.scrutiny", 174, [15, True], [len(plan["scrutiny_targets"]), all(sm) and len(st) == 15], "mismatch idx=%s" % [i for i, x in enumerate(sm) if not x])
zt = [TK[i] for i in range(191, 198)]
zm = [s == "- **%s** (%s). %s" % (z["ref"].replace("Acts.", "").replace(".", ":"), z["section"], z["disposition"]) for s, z in zip(zt, plan["zone_dispositions"])]
C("STR.zones", 191, [7, True], [len(plan["zone_dispositions"]), all(zm)], "mismatch idx=%s; sample plan ref=%s" % ([i for i, x in enumerate(zm) if not x], plan["zone_dispositions"][0]["ref"]))
cal = plan["cal_no_onset"]
C("STR.cal", 200, [True, "6:7,9:31,12:24,16:5,19:20"], [cal["rule"] in TK[199], ",".join(cal["verses_web"])], "toolkit line 200 ends 'Verses: 6:7, 9:31, 12:24, 16:5, 19:20.'")
ends = {t[3] for t in tkp}
C("STR.cal_parent_ends", 200, [5], [sum(1 for v in cal["verses_web"] if pref(v) in ends)])
gl = [all(w in sk(rp[pref("Acts." + r)]) for w in ("λογοσ", "ηυξανεν")) for r in ("6.7", "12.24", "19.20")]
ek = [any(w.startswith("εκκλησι") for w in sk(rp[x])) for x in ((9, 31), (16, 5))]
C("STR.cal_notices", 200, [True, True, True, True, True], gl + ek)
mid = json.loads(rd("pmarks_Acts.json"))["rp_paragraph_midverse"]
C("STR.midverse_addr", 200, [True], [all(r in mid for r in ("Acts.7.2", "Acts.13.16", "Acts.15.7", "Acts.15.13"))])
ln = plan["lens"]
C("STR.lens", 202, [3, "CROSS_BOOK", True], [ln["count"], ln["third_lens_kind"], ln["reason"] in TK[201]])
# ---- section 6: MEASURED-by-measure_a2_acts.py statements, re-measured
def dtok(a, b):
    x, y = sk(rp[a]), sk(sbl[b] if b in sbl else "")
    sm_ = difflib.SequenceMatcher(a=x, b=y, autojunk=False)
    return [(op, " ".join(x[i1:i2]), " ".join(y[j1:j2])) for op, i1, i2, j1, j2 in sm_.get_opcodes() if op != "equal"]
P = {}
P["4:25 SBL skel longer"] = len(sk(sbl[(4, 25)])) > len(sk(rp[(4, 25)]))
feet = sorted(k for k, t in rp.items() if "παρα τουσ ποδασ των αποστολων" in " ".join(sk(t)))
P["apostles feet RP verses"] = feet == [(4, 35), (4, 37), (5, 2)]
diffs = set(k for k in sbl if " ".join(sk(rp[k] + (" " + rp[(19, 41)] if k == (19, 40) else ""))) != " ".join(sk(sbl[k])))
P["7:14,7:16,7:43 differ"] = all(x in diffs for x in ((7, 14), (7, 16), (7, 43)))
P["9:7 no diff"] = (9, 7) not in diffs
P["22:9 RP adds"] = [d for d in dtok((22, 9), (22, 9))]
P["13:32/33 shift"] = {"rp32_tail": " ".join(sk(rp[(13, 32)])[-4:]), "sbl32_tail": " ".join(sk(sbl[(13, 32)])[-4:]), "rp33_head": " ".join(sk(rp[(13, 33)])[:4]), "sbl33_head": " ".join(sk(sbl[(13, 33)])[:4]), "joined_equal": sk(rp[(13, 32)] + " " + rp[(13, 33)]) == sk(sbl[(13, 32)] + " " + sbl[(13, 33)])}
P["13:48 diff"] = dtok((13, 48), (13, 48))
P["15:17/18 words rp,sbl"] = [len(sk(rp[(15, 18)])), len(sk(sbl[(15, 18)])), rp[(15, 17)][-1:], sbl[(15, 17)][-1:]]
P["16:6 diff"] = dtok((16, 6), (16, 6))
P["16:7 ιησου sbl only"] = ["ιησου" in sk(sbl[(16, 7)]), "ιησου" in sk(rp[(16, 7)])]
P["17:26 αιματοσ"] = ["αιματοσ" in sk(rp[(17, 26)]), "αιματοσ" in sk(sbl[(17, 26)])]
P["20:28 diff"] = dtok((20, 28), (20, 28))
P["26:28 diff"] = dtok((26, 28), (26, 28))
P["27:14 diff"] = dtok((27, 14), (27, 14))
P["28:16 words rp,sbl"] = [len(sk(rp[(28, 16)])), len(sk(sbl[(28, 16)]))]
gn = set()
for k, f in dev["formulae"].items():
    if f["family"].startswith("growth_notice") and not f["family"].endswith("control"):
        gn |= set(f["verses_rp"])
P["28:31 no growth formula"] = ["Acts.28.31" not in gn, any(w in sk(rp[(28, 31)]) for w in ("ηυξανεν", "επληθυνετο"))]
P["16:16 opens Εγενετο δε"] = sk(rp[(16, 16)])[:2]
P["διασωθ 27:44/28:1"] = [any(w.startswith("διασωθ") for w in sk(rp[(27, 44)])), any(w.startswith("διασωθ") for w in sk(rp[(28, 1)]))]
P["WEB 1:3 forty days"] = "forty days" in web[(1, 3)]
P["sela_sites"] = {"rp": [(("Acts.%d.%d" % k), w) for k, t in rp.items() for w in sk(t) if "σελα" in w], "sbl": [(("Acts.%d.%d" % k), w) for k, t in sbl.items() for w in sk(t) if "σελα" in w]}
P["CR bytes in 3 witnesses + pmarks"] = sum(rd(n).count("\r") for n in ("Acts_rp.txt", "Acts_sbl.txt", "Acts_web_clean.txt", "pmarks_Acts.json"))
P["fable q on 12:25"] = any("12:25" in (q["question"] + q.get("working_answer", "")) or "12.25" in (q["question"] + q.get("working_answer", "")) for q in plan["for_fable_end_review"])
P["4 top-level keys absent in dev"] = [k in dev for k in ("year_word_but_not_a_dateline", "calendar_dates_not_datelines", "month_or_day_word_not_a_date", "month_or_day_substring_artifacts")]
P["formula keys with _"] = sum(1 for k in dev["formulae"] if "_" in k)
P["WEB 19:7 twelve"] = "twelve" in web[(19, 7)]
for k, v in P.items():
    print("PROV", k, "=>", json.dumps(v, ensure_ascii=False)[:260])
with open(os.path.join(OUT, "k1_strategy.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump({"claims": claims, "provenance_measures": P}, f, ensure_ascii=False, indent=1, default=str)
print("CLAIMS", len(claims), "FAILS", [c["id"] for c in claims if not c["ok"]])
