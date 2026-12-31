"""gen_strategy: builds book_strategy_Acts.md and strategy_plan_Acts.json in OUT from pinned bytes plus plan_def and
gen_text. Every quotation is sliced and re-checked; refuses to write on a failed slice. Prints the numbers audit."""
import json
import re
import sys
from pathlib import Path

OUT = Path(__file__).resolve().parent
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
A = SP / "Acts"
METHOD = SP.parent / "BIBLE_CHUNKING_METHOD.v9.md"
sys.path.insert(0, str(A / "tools"))
sys.path.insert(0, str(OUT))
import acts_lib as L  # noqa: E402
from plan_def import PARENTS, PARTS, PANELS  # noqa: E402
import gen_text as T  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")
W = L.load_witnesses()
WIT = {"RP": W["rp"], "SBL": W["sbl"], "WEB": W["web"]}
NAME = {"RP": "RP", "SBL": "SBLGNT", "WEB": "WEB"}
ORDER = sorted(L.WEB_VERSES)
IDX = {cv: i for i, cv in enumerate(ORDER)}
S3 = json.loads((OUT / "s03_out.json").read_text(encoding="utf-8"))
S5 = json.loads((OUT / "s05_out.json").read_text(encoding="utf-8"))
DEV = json.loads((A / "acts_device_inventory.json").read_text(encoding="utf-8"))
READY = json.loads((A / "acts_start_readiness.v1.json").read_text(encoding="utf-8"))["already_settled_for_acts"]
OMAP = json.loads((A / "web_greek_offset_map.json").read_text(encoding="utf-8"))
QCHECK = []


def p(s):
    c, v = s.split(":")
    return (int(c), int(v))


def f(cv):
    return "%d:%d" % cv


def nverses(s, e):
    return IDX[p(e)] - IDX[p(s)] + 1


def slice_(wit, ref, mode, n):
    t = WIT[wit][p(ref)]
    w = t.split()
    s = t if mode == "full" else " ".join(w[:n] if mode == "head" else w[-n:])
    if s not in t:
        raise SystemExit("REFUSED: slice not verbatim %s %s" % (wit, ref))
    QCHECK.append((wit, ref, s))
    return s


def q(m):
    wit, ref, mode, n = m.group(1), m.group(2), m.group(3), int(m.group(4))
    return "%s %s «%s»" % (NAME[wit], ref, slice_(wit, ref, mode, n))


QRE = re.compile(r"\{\{q\|(RP|SBL|WEB)\|(\d+:\d+)\|(head|tail|full)\|(\d+)\}\}")
parent_of = {}
for pid, s, e, _ in PARENTS:
    for i in range(IDX[p(s)], IDX[p(e)] + 1):
        parent_of[ORDER[i]] = pid
part_of = {}
for wid, s, e in PARTS:
    for i in range(IDX[p(s)], IDX[p(e)] + 1):
        part_of[ORDER[i]] = wid

# ---- plan
plan_parents = [{"id": pid, "start": s, "end": e, "verses": nverses(s, e), "title": t} for pid, s, e, t in PARENTS]
starts = [p(s) for _, s, _, _ in PARENTS[1:]]
plan_parts = []
for wid, s, e in PARTS:
    a, b = IDX[p(s)], IDX[p(e)]
    seams = ["%s/%s" % (f(ORDER[IDX[x] - 1]), f(x)) for x in starts if a < IDX[x] <= b]
    covers = sorted({parent_of[ORDER[i]] for i in range(a, b + 1)})
    plan_parts.append({"id": wid, "start": s, "end": e, "verses": b - a + 1, "parents": covers,
                       "internal_parent_seams": seams})

# ---- generated blocks
B = {}
rows = ["| id | span | verses | WEB opening words (sliced) | seam evidence, both sides |", "|---|---|---|---|---|"]
for (pid, s, e, t), pp in zip(PARENTS, plan_parents):
    close, onset = T.SEAM[pid]
    prev = f(ORDER[IDX[p(s)] - 1]) if IDX[p(s)] else None
    rp = slice_("RP", s, "head", 4)
    ev = ("Close side%s: %s Onset: RP «%s». %s" % ((" (%s)" % prev) if prev else "", close, rp, onset))
    rows.append("| %s | %s-%s | %d | %s | %s |" % (pid, s, e, pp["verses"], slice_("WEB", s, "head", 6), ev))
B["PARENT_TABLE"] = "\n".join(rows)
rows = ["| id | span | verses | parents | internal parent seams |", "|---|---|---|---|---|"]
for pt in plan_parts:
    rows.append("| %s | %s-%s | %d | %s | %s |" % (pt["id"], pt["start"], pt["end"], pt["verses"],
                                                  ", ".join(pt["parents"]),
                                                  "; ".join("internal parent seam " + x
                                                            for x in pt["internal_parent_seams"]) or "none"))
B["PART_TABLE"] = "\n".join(rows)
fam = S3["families"]
rows = ["| family | RP verses | count | use in this strategy |", "|---|---|---|---|"]
for n, vs in fam.items():
    rows.append("| %s | %s | %d | %s |" % (n, " ".join(vs), len(vs), T.FAMILY_USE[n]))
B["FAMILY_TABLE"] = "\n".join(rows)
sw = S3["notice_sweep"]
fs = S3["frame_sweep"]
B["SWEEP_LIST"] = "\n".join([
    "- growth formula (λόγος with ηὔξανεν in one verse): RP %s; SBLGNT %s." % (" ".join(sw["logos_euxanen"]["rp"]), " ".join(sw["logos_euxanen"]["sbl"])),
    "- churches notice (μὲν οὖν with the churches as subject): RP %s; SBLGNT %s." % (" ".join(sw["ekklesiai_men_oun"]["rp"]), " ".join(sw["ekklesiai_men_oun"]["sbl"])),
    "- stem προσετ- (added): RP %s. Of these, 10:48 is a verb of commanding and 13:36 is David's burial (INFERRED from the sliced verses)." % " ".join(sw["prostith"]["rp"]),
    "- stem ἐπληθυν- (multiplied): RP %s (7:17 is inside Stephen's speech)." % " ".join(sw["plethyn"]["rp"]),
    "- ἀριθμός (number): RP %s (5:36 is inside Gamaliel's speech). 28:31 ends with ἀκωλύτως and carries no growth formula." % " ".join(sw["arithmos"]["rp"]),
    "- reaction openers ἀκούσαντες δέ: RP %s." % " ".join(fs["akousantes_de"]["rp"]),
    "- interruptions: λαλούντων δέ %s; ἔτι λαλοῦντος %s; ἤκουον δὲ αὐτοῦ %s; ἀπολογουμένου %s." % tuple(" ".join(fs[k]["rp"]) for k in ("lalounton_de", "eti_lalountos", "ekouon_de_autou", "apologoumenou")),
    "- ταῦτα εἰπών: RP %s; SBLGNT %s. τοῦτο εἰπών: %s." % (" ".join(fs["tauta_eipon"]["rp"]), " ".join(fs["tauta_eipon"]["sbl"]), " ".join(fs["touto_eipon"]["rp"])),
    "- letter formulae: χαίρειν RP %s; farewell RP %s, SBLGNT %s." % (" ".join(fs["chairein"]["rp"]), " ".join(fs["errosthe"]["rp"]), " ".join(fs["errosthe"]["sbl"])),
])
edges = []
starts_set = {s for _, s, _, _ in PARENTS}
ends_set = {e for _, _, e, _ in PARENTS}
for n, vs in fam.items():
    a = [v for v in vs if v in starts_set]
    z = [v for v in vs if v in ends_set]
    if a or z:
        edges.append("%s: at a parent start %s; at a parent end %s" % (n, " ".join(a) or "none", " ".join(z) or "none"))
B["EDGE_LIST"] = "; ".join(edges) + "."
items = [x["item"] for x in DEV["for_fable_end_review"]]
B["DEVICE_ITEMS"] = "\n".join("- %s: %s" % (it, d) for it, d in zip(items, T.DEVICE_DISP))
zones = sorted({tuple(int(g) for g in z["ref"].split(".")[1:]) for z in OMAP["zones"]})
zrefs = ["Acts.%d.%d" % cv for cv in zones]
B["ZONE_LIST"] = "\n".join("- %s (%s): %s" % (r, ", ".join(sorted(z["kind"] for z in OMAP["zones"] if z["ref"] == r)), T.ZONE_DISP[r]) for r in zrefs)
web_follows = {"2:10/2:11": "RP", "2:47/3:1": "neither visibly (WEB renders no word at 3:1's head for the phrase)",
               "3:19/3:20": "RP", "5:39/5:40": "RP", "13:32/13:33": "SBLGNT", "13:38/13:39": "RP",
               "24:18/24:19": "not determinable from the slices", "25:7/25:8": "a two-word variant, not a clean shift"}
rows = ["| pair | RP end / next head | SBLGNT end / next head | WEB divides as (INFERRED) |", "|---|---|---|---|"]
for sh in S5["shifts"]:
    a, b = sh["pair"].split("/")
    rows.append("| %s | «%s» / «%s» | «%s» / «%s» | %s |" % (sh["pair"], slice_("RP", a, "tail", 4), slice_("RP", b, "head", 3),
                                                          slice_("SBL", a, "tail", 4), slice_("SBL", b, "head", 3), web_follows[sh["pair"]]))
B["SHIFT_TABLE"] = "\n".join(rows)
pairs = [("2:36", "2:37"), ("3:26", "4:1"), ("5:39", "5:40"), ("7:53", "7:54"), ("10:43", "10:44"), ("13:41", "13:42"),
         ("17:31", "17:32"), ("19:40", "19:41"), ("20:35", "20:36"), ("22:21", "22:22"), ("26:23", "26:24"), ("28:28", "28:29")]
spans = [("2:16", "2:21"), ("2:25", "2:28"), ("8:32", "8:33"), ("13:33", "13:35"), ("15:15", "15:18"), ("28:25", "28:27"),
         ("15:23", "15:29"), ("23:26", "23:30")]
same = [x for x in pairs if parent_of[p(x[0])] == parent_of[p(x[1])]]
spn = [x for x in spans if len({parent_of[ORDER[i]] for i in range(IDX[p(x[0])], IDX[p(x[1])] + 1)}) == 1]
B["SAMEPARENT"] = ("Same-parent check (MEASURED by gen_strategy.py): %d of %d speech-end and reaction or interruption pairs lie in one parent (%s); %d of %d quotation and letter spans lie in one parent (%s). The speech-end verses are INFERRED; the reaction and interruption verses are MEASURED (s03) or sliced (s05)."
                   % (len(same), len(pairs), ", ".join("%s/%s" % x for x in pairs), len(spn), len(spans), ", ".join("%s-%s" % x for x in spans)))
targets = READY["prepared_scrutiny_targets"]
B["SCRUTINY_TABLE"] = "\n".join("- **%s**: %s" % (t, d) for t, d in zip(targets, T.SCRUTINY))
lines = METHOD.read_text(encoding="utf-8").split("\n")
OBL_SLOT = {230: "§10 C1-C15: every convention is given as a pattern and the check it needs; whether each check exists is not this lane's to settle.",
            231: "§10 C10: the fields, the one annotation form, and the tiers of negative and mark-layer claims (Acts has no language zone).",
            232: "§10 C11 (placeholders) and C8 (zone-verse references).",
            233: "§10 cross-check line: C10 and C12 are stated so that they do not collide (the file name goes in the provenance field, never in row prose).",
            234: "§10 last paragraph: a later ruling is applied in one sweep, or the close record lists the rows left in the earlier form.",
            316: "§3 and §10 C7: duties (a) and (b), restated so as to reach every case the record's text reaches."}
obl = []
for rng in ((157, 352), (562, 689), (690, 997)):
    for i in range(rng[0], min(rng[1], len(lines)) + 1):
        if re.match(r"^\s*(?:\d+\.\s*)?\[pre-writer\]", lines[i - 1]):   # a marked obligation, not a mention
            obl.append("| %d | %s | %s |" % (i, lines[i - 1].strip()[:80].replace("|", "/"), OBL_SLOT.get(i, "UNMAPPED")))
B["OBLIGATIONS"] = "| method line | obligation (first words, sliced) | where this strategy meets it |\n|---|---|---|\n" + "\n".join(obl)
B["NPARENTS"], B["NPARTS"], B["NWEB"] = str(len(PARENTS)), str(len(PARTS)), str(len(ORDER))
B["PANELS"] = "; ".join("%s %s-%s (%d verses)" % (i, s, e, nverses(s, e)) for i, s, e in PANELS)
B["FACTS"] = json.dumps(S3["facts"]["rp_midverse_list"])

md = (OUT / "strategy_template.md").read_text(encoding="utf-8")
for k, v in B.items():
    md = md.replace("{{%s}}" % k, v)
md = QRE.sub(q, md)
md = md.replace("{{QCOUNT}}", str(len(QCHECK)))
for o in obl:
    if "UNMAPPED" in o:
        print("UNMAPPED OBLIGATION:", o[:200])
if "{{" in md or "UNMAPPED" in md:
    raise SystemExit("REFUSED: unfilled placeholder or unmapped obligation: %s" % re.findall(r"\{\{[^}]*\}\}|UNMAPPED", md)[:5])
for wit, ref, s in QCHECK:     # the mechanical re-check of the finished artefact
    if s not in WIT[wit][p(ref)] or s not in md:
        raise SystemExit("REFUSED: quotation re-check failed %s %s" % (wit, ref))

plan = {"book": "Acts", "face": "WEB", "parents": plan_parents, "parts": plan_parts,
        "lens": {"count": 3, "reason": T.LENS_REASON,"third_lens_kind": "CROSS_BOOK"},
        "scrutiny_targets": [{"target": t, "section": "§7", "disposition": d} for t, d in zip(targets, T.SCRUTINY)],
        "device_review_items": [{"item": it, "section": "§2", "disposition": d} for it, d in zip(items, T.DEVICE_DISP)],
        "zone_dispositions": [{"ref": r, "section": "§3", "disposition": T.ZONE_DISP[r]} for r in zrefs],
        "cal_no_onset": {"rule": T.ONSET_RULE, "verses_web": ["6:7", "9:31", "12:24", "16:5", "19:20"]},
        "for_fable_end_review": [{"question": a, "working_answer": b, "evidence": c} for a, b, c in T.FABLE]}
(OUT / "book_strategy_Acts.md").write_bytes(md.encode("utf-8"))
(OUT / "strategy_plan_Acts.json").write_bytes((json.dumps(plan, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))

# ---- numbers audit (E-65): every number of two or more digits that is not a verse reference
txt = re.sub(r"\d{4}-\d{2}-\d{2}", " ", md)
txt = re.sub(r"\d+:\d+(?:-\d+(?::\d+)?)?(?:/\d+:\d+)?", " ", txt)
txt = re.sub(r"[A-Za-z§+_\-\.]\d+", " ", txt)
nums = sorted({int(x) for x in re.findall(r"(?<![\w.])(\d{2,})(?![\w:])", txt)})
(OUT / "numbers_found.json").write_text(json.dumps(nums), encoding="utf-8", newline="\n")
print("quotations checked:", len(QCHECK), "| lines:", md.count("\n") + 1, "| parents", len(PARENTS), "parts", len(PARTS))
print("numbers:", nums)
print("parts:", [(x["id"], x["verses"]) for x in plan_parts])
print("same-parent:", len(same), len(pairs), "spans:", len(spn), len(spans))
print("obligation lines:", [o.split("|")[1].strip() for o in obl])
