"""Lane C1 unit 6: numbers audit listing, coverage, provenance (MEASURED without script), plan-md agreement, find-string
uniqueness. Writes unit_audit.json."""
import json, re, sys
sys.dont_write_bytecode = True
from c1_common import *
assert not verify_all()
al = load_actslib()
R = {"unit": "audit", "script": "c1_s07_audit.py", "problems": []}
W = al.load_witnesses(); WEB = W["web"]
md = rt("md"); mdl = md.split("\n"); plan = rj("plan"); inv = rj("devinv"); rd = rj("readiness")
# ---- numbers: strip refs, spans, identifiers; list what remains (>=2 digits)
STRIP = [r"\b\d+:\d+(?:-\d+(?::\d+)?)?[a-b]?", r"\b(?:OW|E|L)-\d+", r"\bC\d+\b", r"\bs0\d\w*", r"\b[WP]\d\d\b", r"\bv\d\b", r"\ba\d\b", r"#e\d",
         r"U\+[0-9A-F]+", r"\b\d+\.\d+\b", r"Luke \d+", r"Gal \d+", r"Rom \d+", r"Cor \d+"]
nums = []
for i, l in enumerate(mdl, 1):
    t = l
    for p in STRIP: t = re.sub(p, " ", t)
    for m in re.finditer(r"(?<![\w])(\d{2,})(?![\w])", t):
        s = max(0, m.start() - 30); nums.append([i, m.group(1), t[s:m.end() + 20].strip()])
R["numbers"] = nums
# ---- coverage
st_plan = [x["target"] for x in plan["scrutiny_targets"]]
R["scrutiny_targets_verbatim_equal_readiness"] = st_plan == rd["already_settled_for_acts"]["prepared_scrutiny_targets"]
R["scrutiny_target_sections"] = sorted({x["section"] for x in plan["scrutiny_targets"]})
md7 = {}
for l in mdl[303:318]:
    m = re.match(r"- \*\*(.+?)\*\*: (.*)$", l)
    if m: md7[m.group(1)] = m.group(2)
R["md7_targets_present"] = {t: (t in md7) for t in st_plan}
R["md7_text_equals_plan"] = {x["target"]: md7.get(x["target"]) == x["disposition"] for x in plan["scrutiny_targets"]}
R["scrutiny_disposition_lengths"] = [len(x["disposition"]) for x in plan["scrutiny_targets"]]
ffer = [x["item"] for x in inv["for_fable_end_review"]]
dri = plan["device_review_items"]
R["device_items_verbatim"] = [d["item"] == f for d, f in zip(dri, ffer)] if len(dri) == len(ffer) else ["LEN", len(dri), len(ffer)]
R["device_items_sections"] = [d["section"] for d in dri]
R["device_items_in_md2"] = [any(l.startswith("- " + d["item"]) for l in mdl[42:110]) for d in dri]
R["device_items_disp_equal_md"] = [any((d["item"] + ": " + d["disposition"]) in l for l in mdl[102:110]) for d in dri]
R["device_items_disposition_lengths"] = [len(d["disposition"]) for d in dri]
sec7 = "\n".join(mdl[300:339])
risks = ["8:37", "15:34", "24:6b-8a", "28:29", "15:20", "15:29", "21:25", "2:37-41", "7:54-60", "13:42-52", "17:32-34", "16:10", "20:5", "21:1", "27:1", "Luke 24"]
R["hardness_risks_in_section7"] = {r: (r in sec7) for r in risks}
# ---- provenance: MEASURED with no script named in its parenthetical / clause
SCR = re.compile(r"s0\d|\.py|validator")
nos = []
for i, l in enumerate(mdl, 1):
    for m in re.finditer(r"MEASURED", l):
        a = l.rfind("(", 0, m.start()); b = l.find(")", m.end())
        if a != -1 and b != -1 and l.rfind(")", 0, m.start()) < a:
            scope = l[a:b + 1]
        else:
            scope = l
        if not SCR.search(scope):
            nos.append([i, l[max(0, m.start() - 70):m.end() + 25].replace("\n", " ")])
R["measured_without_script"] = nos
R["measured_total"] = md.count("MEASURED")
R["measured_on_unstaged"] = [[i, l[:140]] for i, l in enumerate(mdl, 1) if "MEASURED" in l and re.search(r"Western|Bezae|apparatus|ancient version|Septuagint|LXX|ACT24", l)]
# ---- plan-md agreement: lens, cal_no_onset
R["plan_lens"] = {kk: plan["lens"][kk] for kk in ("count", "third_lens_kind")}
R["md_lens_line"] = mdl[474]
R["cal_no_onset_verses"] = plan["cal_no_onset"]["verses_web"]
R["md_rule2_line"] = mdl[94]
R["plan_ffer_n"] = len(plan["for_fable_end_review"])
# ---- E-23 scan of the parent table
e23 = []
for i in range(237, 278):
    l = mdl[i - 1]
    for w in ("WEB paragraph", "footnote", "capital", "punctuat", "sign", "we ", "first-person", "chapter"):
        if w.lower() in l.lower(): e23.append([i, w])
R["e23_mentions_parent_table"] = e23
# ---- English phrase checks
R["web_1_8"] = WEB[(1, 8)][-70:]; R["web_13_47"] = WEB[(13, 47)][-70:]; R["web_9_31"] = WEB[(9, 31)][:80]
# ---- uniqueness of proposed find strings
finds = json.loads(open(os.path.join(OUT, "finds.json"), encoding="utf-8").read())
R["find_counts"] = {f: md.count(f) for f in finds}
print(json.dumps({kk: v for kk, v in R.items() if kk not in ("numbers",)}, ensure_ascii=False)[:9000])
print("NUMBERS", len(nums))
for x in nums: print("N", x[0], x[1], "|", x[2][:70])
print("sha", wjson("unit_audit.json", R))
