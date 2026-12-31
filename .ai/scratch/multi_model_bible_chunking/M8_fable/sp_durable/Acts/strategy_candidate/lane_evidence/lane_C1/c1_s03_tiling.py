"""Lane C1 unit 2: tiling, spans, seams, panels, WEB/RP onset slices, independence check. Writes unit_tiling.json."""
import json, re, sys
sys.dont_write_bytecode = True
from c1_common import *
assert not verify_all()
al = load_actslib()
R = {"unit": "tiling", "script": "c1_s03_tiling.py", "problems": []}
def prob(s):
    R["problems"].append(s)
def k(s):
    c, v = s.split(":"); return (int(c), int(v))
def ks(t):
    return "%d:%d" % t
# independent WEB face from the WEB file itself
ch = None; web_lines = {}; empties = set()
for line in rt("web").split("\n"):
    if line.startswith("===== ACTS "):
        ch = int(line.split()[2])
    elif line.startswith("[v] "):
        n, text = (line[4:].split(" ", 1) + [""])[:2]
        if text.strip() == "[fn]":
            empties.add((ch, int(n)))
        else:
            web_lines[(ch, int(n))] = text
WEBI = set(web_lines)
R["web_file_verse_lines"] = len(WEBI); R["web_file_empty_markers"] = sorted(ks(x) for x in empties)
R["web_file_equals_actslib_WEB_VERSES"] = (WEBI == set(al.WEB_VERSES))
R["actslib_WEB_minus_file"] = sorted(ks(x) for x in set(al.WEB_VERSES) - WEBI)
R["file_minus_actslib_WEB"] = sorted(ks(x) for x in WEBI - set(al.WEB_VERSES))
vin = rj("vinv")["chapters"]
cnt = {}
for c, v in WEBI: cnt[c] = cnt.get(c, 0) + 1
R["vinv_equals_file_counts"] = all(cnt[int(c)] == n for c, n in vin.items()) and len(vin) == len(cnt)
R["vinv_total"] = rj("vinv")["total_verses"]
R["chapters_count_ne_last_verse"] = sorted(c for c in cnt if cnt[c] != max(v for cc, v in WEBI if cc == c))
ORDER = sorted(WEBI)
IDX = {v: i for i, v in enumerate(ORDER)}
def members(a, b):
    return [v for v in ORDER if a <= v <= b]
# md tables
md = rt("md").split("\n")
par_md = []
for l in md[236:277]:
    cells = [c.strip() for c in l.strip().strip("|").split("|")]
    sp = cells[1].split("-")
    par_md.append({"id": cells[0], "start": sp[0], "end": sp[1], "verses": int(cells[2]), "web_open": cells[3], "evidence": "|".join(cells[4:])})
part_md = []
for l in md[361:373]:
    cells = [c.strip() for c in l.strip().strip("|").split("|")]
    sp = cells[1].split("-")
    seams = re.findall(r"internal parent seam (\d+:\d+/\d+:\d+)", cells[4])
    part_md.append({"id": cells[0], "start": sp[0], "end": sp[1], "verses": int(cells[2]), "parents": [x.strip() for x in cells[3].split(",")], "seams": seams})
R["md_parent_rows"] = len(par_md); R["md_part_rows"] = len(part_md)
plan = rj("plan")
def norm_ref(s):
    s = s.replace("Acts.", "").replace(".", ":") if s.startswith("Acts.") else s
    return s
# parents: md vs plan
pp = plan["parents"]
R["plan_parent_fields_example"] = {k2: pp[0][k2] for k2 in pp[0]}
mism = []
for a, b in zip(par_md, pp):
    if (a["id"], a["start"], a["end"], a["verses"]) != (b["id"], norm_ref(str(b["start"])), norm_ref(str(b["end"])), b["verses"]):
        mism.append([a["id"], a["start"], a["end"], a["verses"], b["id"], b["start"], b["end"], b["verses"]])
R["parents_md_vs_plan_mismatch"] = mism if len(par_md) == len(pp) else ["LENGTH", len(par_md), len(pp)]
# re-derive each parent
seen = []
pres = []
for i, p in enumerate(par_md):
    a, b = k(p["start"]), k(p["end"])
    m = members(a, b)
    ok_ends = a in WEBI and b in WEBI
    pres.append([p["id"], p["start"], p["end"], p["verses"], len(m), ok_ends])
    if len(m) != p["verses"]:
        prob("parent %s count stated %d measured %d" % (p["id"], p["verses"], len(m)))
    if not ok_ends:
        prob("parent %s starts or ends off the WEB face" % p["id"])
    if i == 0 and a != ORDER[0]:
        prob("first parent does not start at 1:1")
    if i > 0 and IDX[k(par_md[i - 1]["end"])] + 1 != IDX[a]:
        prob("gap/overlap before %s" % p["id"])
    seen += m
R["parents_measured"] = pres
R["parents_tile_exactly_once"] = (sorted(seen) == ORDER and len(seen) == len(set(seen)))
R["parents_total"] = len(seen)
crossing_empty = []
for p in par_md:
    a, b = k(p["start"]), k(p["end"])
    for e in empties:
        if a < e < b:
            crossing_empty.append([p["id"], ks(e)])
R["parents_running_across_empty_markers"] = crossing_empty
# parts
pt = plan["parts"]
pmis = []
for a, b in zip(part_md, pt):
    bs = [norm_ref(x) if isinstance(x, str) else x for x in b.get("internal_parent_seams", [])]
    if (a["id"], a["start"], a["end"], a["verses"], a["parents"]) != (b["id"], norm_ref(str(b["start"])), norm_ref(str(b["end"])), b["verses"], b["parents"]) or a["seams"] != bs:
        pmis.append([a, b])
R["parts_md_vs_plan_mismatch"] = pmis if len(part_md) == len(pt) else ["LENGTH", len(part_md), len(pt)]
R["plan_part_seams_example"] = pt[0].get("internal_parent_seams")
pid = {p["id"]: p for p in par_md}
seen = []; partres = []
for i, w in enumerate(part_md):
    a, b = k(w["start"]), k(w["end"])
    m = members(a, b)
    contained = [p["id"] for p in par_md if a <= k(p["start"]) and k(p["end"]) <= b]
    straddle = [p["id"] for p in par_md if (k(p["start"]) < a <= k(p["end"])) or (k(p["start"]) <= b < k(p["end"]))]
    seams = ["%s/%s" % (pid[contained[j]]["end"], pid[contained[j + 1]]["start"]) for j in range(len(contained) - 1)]
    partres.append([w["id"], w["verses"], len(m), contained == w["parents"], straddle, seams == w["seams"]])
    if len(m) != w["verses"]: prob("part %s count stated %d measured %d" % (w["id"], w["verses"], len(m)))
    if contained != w["parents"]: prob("part %s parents stated %s measured %s" % (w["id"], w["parents"], contained))
    if straddle: prob("part %s breaks parent %s" % (w["id"], straddle))
    if seams != w["seams"]: prob("part %s seams stated %s measured %s" % (w["id"], w["seams"], seams))
    if i > 0 and IDX[k(part_md[i - 1]["end"])] + 1 != IDX[a]: prob("gap/overlap before part %s" % w["id"])
    seen += m
R["parts_measured"] = partres
R["parts_tile_exactly_once"] = (sorted(seen) == ORDER and len(seen) == len(set(seen)))
R["part_mean"] = round(len(ORDER) / len(part_md), 2)
# panels (section 1 line 20)
pan = re.findall(r"([IVX]+) (\d+:\d+)-(\d+:\d+) \((\d+) verses\)", md[19])
panres = []
starts = {p["start"] for p in par_md}; ends = {p["end"] for p in par_md}
for nm, a, b, n in pan:
    m = members(k(a), k(b))
    panres.append([nm, a, b, int(n), len(m), a in starts, b in ends])
    if len(m) != int(n): prob("panel %s stated %s measured %d" % (nm, n, len(m)))
    if a not in starts or b not in ends: prob("panel %s edge not a parent edge" % nm)
R["panels"] = panres; R["panel_sum"] = sum(int(x[3]) for x in pan)
# WEB opening words and RP onset words per parent
wits = al.load_witnesses(); RP = wits["rp"]; SBL = wits["sbl"]
openres = []
for p in par_md:
    v = k(p["start"])
    wo = p["web_open"]
    raw = web_lines[v]
    rpq = re.search(r"Onset: RP «([^»]+)»", p["evidence"])
    rq = rpq.group(1) if rpq else None
    openres.append([p["id"], raw.startswith(wo), (RP[v].startswith(rq) if rq else None)])
    if not raw.startswith(wo): prob("WEB opening words of %s not a prefix slice at %s: %r" % (p["id"], p["start"], wo))
    if rq is None or not RP[v].startswith(rq): prob("RP onset of %s not a prefix slice: %r" % (p["id"], rq))
R["opening_slices_bad"] = [x for x in openres if not (x[1] and x[2])]
# pilcrow and WEB-paragraph claims inside the parent table
pm = rj("pmarks")
RPP = {norm_ref(x) for x in pm["rp_paragraph_starts"]}
WPP = {norm_ref(x) for x in pm["web_paragraph_starts"]}
pc = []
for p in par_md:
    for v in re.findall(r"RP pilcrow (?:at )?(\d+:\d+)", p["evidence"]):
        if v not in RPP: prob("%s claims RP pilcrow at %s; pmarks has none" % (p["id"], v))
        pc.append(v)
    if "no WEB paragraph start" in p["evidence"] or "No WEB paragraph starts here" in p["evidence"]:
        if p["start"] in WPP: prob("%s claims no WEB paragraph start but pmarks has one at %s" % (p["id"], p["start"]))
        pc.append("noWEB:" + p["start"])
    if "Chapter-first verse" in p["evidence"] and not p["start"].endswith(":1"):
        prob("%s says chapter-first but starts %s" % (p["id"], p["start"]))
R["pilcrow_and_web_claims_checked"] = pc
# independence check (section 4 lines 197-198)
ons = [p["start"] for p in par_md[1:]]
w_yes = [v for v in ons if v in WPP]; w_no = [v for v in ons if v not in WPP]
r_yes = [v for v in ons if v in RPP]; r_no = [v for v in ons if v not in RPP]
R["independence"] = {"onsets": len(ons), "web_para": len(w_yes), "web_no": w_no, "rp_pilcrow": len(r_yes), "rp_no": r_no,
                     "rp_no_all_chapter_first": all(v.endswith(":1") for v in r_no),
                     "chapter_first_onsets": [v for v in ons if v.endswith(":1")],
                     "chapter_first_onsets_with_rp_pilcrow": [v for v in ons if v.endswith(":1") and v in RPP]}
R["parent_onsets_without_rp_pilcrow_or_chapter_start"] = [v for v in ons if v not in RPP and not v.endswith(":1")]
R["parent_onsets_where_only_marks"] = "see devices unit"
print(json.dumps({k2: R[k2] for k2 in R if k2 not in ("parents_measured", "parts_measured")}, ensure_ascii=False)[:5000])
print("parts", R["parts_measured"])
print("sha", wjson("unit_tiling.json", R))
