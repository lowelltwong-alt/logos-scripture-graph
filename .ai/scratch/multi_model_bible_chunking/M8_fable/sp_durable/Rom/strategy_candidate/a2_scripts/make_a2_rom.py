"""Romans strategy a2 reconcile (orchestrator, claude-opus-5-5, grader_fallback OW-25; no Fable call).

Reads the exact corrections from blind checks C1 and C2 (their own JSON, pinned by sha256; nothing retyped), applies
each count-asserted to book_strategy_Rom.a1.md / strategy_plan_Rom.a1.json, adds the orchestrator's working answer on
C2 D6 (option b) with a measured verse-head scan, adds for_fable_end_review items, and writes a2 to OUT (dry dir).
usage: make_a2_rom.py OUTDIR      (writes create-only; never writes in SP)
"""
import hashlib, json, re, sys, unicodedata
from pathlib import Path

ROM = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom")
SC = ROM / "strategy_candidate"
LANES = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_p0")
OUT = Path(sys.argv[1])
sys.path.insert(0, str(ROM / "tools"))
import rom_lib as R  # noqa: E402

PINS = {SC / "book_strategy_Rom.a1.md": "ab37300f3941", SC / "strategy_plan_Rom.a1.json": "72f674a72730",
        LANES / "lane_C1" / "strategy_check_c1.json": "1a1923a99a756d85de5a3fe4292f6607d5b0ad72ae84a7450f8a0640b37eeef8",
        LANES / "lane_C2" / "strategy_check_c2.json": "8f4aff7947427af4f1ba6988ee58b1acb2fea6c3c11cc7f26c1810b3503635ba"}
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
for p, want in PINS.items():
    got = sha(p.read_bytes())
    assert got.startswith(want), (p, got)

md = (SC / "book_strategy_Rom.a1.md").read_text(encoding="utf-8")
plan = json.loads((SC / "strategy_plan_Rom.a1.json").read_text(encoding="utf-8"))
c1 = json.loads((LANES / "lane_C1" / "strategy_check_c1.json").read_text(encoding="utf-8"))
c2 = json.loads((LANES / "lane_C2" / "strategy_check_c2.json").read_text(encoding="utf-8"))


def walk(o, fn):
    if isinstance(o, dict):
        return {k: walk(v, fn) for k, v in o.items()}
    if isinstance(o, list):
        return [walk(v, fn) for v in o]
    return fn(o) if isinstance(o, str) else o


def plan_count(o, s):
    n = [0]
    walk(o, lambda x: n.__setitem__(0, n[0] + x.count(s)) or x)
    return n[0]


applied = []
for lane, chk in (("C1", c1), ("C2", c2)):
    for d in chk["defects"]:
        ecs = d.get("exact_correction")
        if not ecs:
            continue
        for e in (ecs if isinstance(ecs, list) else [ecs]):
            if e["file"].endswith(".json"):
                n = plan_count(plan, e["find"])
                assert n == 1, (lane, d["id"], "plan", n)
                plan = walk(plan, lambda x, e=e: x.replace(e["find"], e["replace"]))
                tgt = "plan"
            else:
                n = md.count(e["find"])
                assert n == 1, (lane, d["id"], "md", n)
                md = md.replace(e["find"], e["replace"])
                tgt = "md"
            applied.append({"lane": lane, "defect": d["id"], "file": tgt})
assert len(applied) == 14, len(applied)  # C1: D1 x2, D2 x2, D3-D7; C2: D1-D5

# ---- C2 D6: measure the verse-head scan before stating it ----
rp = {}
for line in (ROM / "Rom_rp.txt").read_text(encoding="utf-8").splitlines():
    ref, body = line.split("\t", 1)
    c, v = ref.split(".")[1:]
    rp["%s:%s" % (c, v)] = R.skeleton(body).split()
heads = lambda w: [r for r, ws in rp.items() if ws and ws[0] == w]  # noqa: E731
DIO, HOSTE = heads("διο"), heads("ωστε")
assert DIO == ["1:24", "2:1", "4:22", "13:5", "15:7", "15:22"], DIO
assert HOSTE == ["7:4", "7:12", "13:2"], HOSTE  # C2 listed 7:12 13:2; the scan also finds 7:4
OUN = ["6:12", "13:7", "14:13", "14:16"]
assert all("ουν" in rp[r][:3] for r in OUN)
LIST = set(plan["cal_no_onset"]["verses_web"])
ORDER = list(rp)
OFF = sorted((r for r in set(DIO + HOSTE + OUN) if r not in LIST), key=ORDER.index)
print("off_list", OFF, file=sys.stderr)
assert len(LIST) == 46
OPENERS = [r for r in OFF if r in {x["start"] for x in plan["parents"]}]
assert OPENERS == ["2:1", "14:13", "15:22"], OPENERS

WA = "orchestrator working answer, claude-opus-5-5, grader_fallback (OW-25); no Fable call"
P2 = ("\n\nScope of the onset list (a2; blind check C2 D6, option b; " + WA + "). The cal_no_onset verse list, and so "
      "convention C1, is family-bound: an inferential opening outside the families falls under the rule's wording but "
      "not under its list. RP verse heads (MEASURED by make_a2_rom.py on the skeleton): dio at 1:24 2:1 4:22 13:5 15:7 "
      "15:22; hoste at 7:4 7:12 13:2 (C2 listed 7:12 and 13:2); oun within the first three words at 6:12 13:7 14:13 14:16 (hortatory or prohibitive "
      "by C2's reading, REPORTED). Of these, OFFLIST are not on the 46-verse list. Three open "
      "parents: 2:1 (P04), where the APOSTROPHE family drives the seam and the §5 table already records the dio's "
      "link to 1:32 as evidence against; and 14:13 (P31) and 15:22 (P35), where §5 now records each link as evidence against its seam. Whether the list should "
      "carry non-family inferentials is for Fable (for_fable_end_review).").replace("OFFLIST", " ".join(OFF))
anchor = [i for i, l in enumerate(md.split("\n")) if l.startswith("Device-onset decision (cal_no_onset;")]
assert len(anchor) == 1
lines = md.split("\n")
lines[anchor[0]] += P2
md = "\n".join(lines)

P5 = ("Seam evidence added in a2 (C2 D6, option b; " + WA + "). At 14:12/14:13 (P31) the meketi oun of 14:13 is an "
      "inferential that continues the judging of 14:10-12 on the same subject: evidence against the seam; the rival "
      "14:1-14:23 as one parent is recorded here and in for_fable_end_review. At 15:21/15:22 (P35) the dio kai of 15:22 "
      "is an inferential tying the hindrance to 15:20-21: evidence against the seam. Neither is first tested in the "
      "parent table as a conclusion of the row before it; both grades stay B as a1 drew them, for Fable.\n\n")
assert md.count("\n## §6 ") == 1
md = md.replace("\n## §6 ", "\n" + P5 + "## §6 ", 1)

VN = ("Version a2 (orchestrator reconcile, 2026-12-09): a1 corrected by the 14 exact corrections of blind checks C1 "
      "(D1-D7) and C2 (D1-D5), each applied by make_a2_rom.py from the lane's own JSON and count-asserted, with the "
      "orchestrator's working answer on C2 D6 (option b) in §2 and §5. No seam moved. Four for_fable_end_review items "
      "added.\n\n")
assert md.count("\n## §1 ") == 1
md = md.replace("\n## §1 ", "\n" + VN + "## §1 ", 1)

C2N = c2.get("notes_for_fable") or c2.get("for_fable_notes") or c2.get("fable_notes")
NEW = [
    {"question": "Is the device-onset list (cal_no_onset, convention C1) family-bound, or does it extend to inferential "
                 "openings outside the families (dio, a hortatory oun, hoste)?",
     "working_answer": "Family-bound in a2 (C2 D6 option b; " + WA + "). The non-family openings are disclosed in §2; "
                       "the two that open parents (14:13, 15:22) carry their counter-evidence in §5.",
     "evidence": "strategy_check_c2.json D6; make_a2_rom.py verse-head scan (MEASURED: dio and hoste lists, oun position)."},
    {"question": "14:12/14:13: does P31 stand as a parent of its own, or 14:1-14:23 as one parent?",
     "working_answer": "Keep 14:12/14:13 at grade B as a1 drew it; the rival 14:1-14:23 is recorded.",
     "evidence": "C2 Stage B (ARGUABLE, no rival named in a1) and D6; §5 a2 note."},
    {"question": "C2's notes, not counted as defects: the 8:17/8:18 seam (grade C) falls on the W4/W5 part boundary; W3 "
                 "is the heaviest part; §8 rule 9 fixes the run length at four while C9 calls that value ASSUMED; four "
                 "parents record a rival without a C grade.",
     "working_answer": "No change in a2.",
     "evidence": "strategy_check_c2.json" + (" (" + next(k for k in ("notes_for_fable", "for_fable_notes", "fable_notes") if c2.get(k)) + ")" if C2N else "") + "."},
    {"question": "Lane S's sweep lists (9 citation-form and 8 question-form verses the inventory families do not carry; "
                 "C1 confirmed all 17): extend the formula-defined families, or keep the lists disclosed beside them?",
     "working_answer": "Inventory unchanged in Phase 0: the families are formula-defined, and 9:9 and 13:9 are "
                       "introduced by a phrase, not a verb of saying (C1, INFERRED). The lists stay disclosed in §2.",
     "evidence": "strategy_check_c1.json; §2 'Forms the families do not carry'."},
]
plan["for_fable_end_review"] = plan["for_fable_end_review"] + NEW

OUT.mkdir(parents=True, exist_ok=True)
mdb = md.encode("utf-8")
pb = (json.dumps(plan, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
rec = {"schema": "rom_a2_reconciliation.v1", "a1_md": PINS[SC / "book_strategy_Rom.a1.md"],
       "a1_plan": PINS[SC / "strategy_plan_Rom.a1.json"],
       "c1": PINS[LANES / "lane_C1" / "strategy_check_c1.json"], "c2": PINS[LANES / "lane_C2" / "strategy_check_c2.json"],
       "applied": applied, "judgement": {"C2 D6": "option b; " + WA},
       "measured": {"openers": OPENERS, "dio": DIO, "hoste": HOSTE, "oun_head": OUN, "off_list": OFF, "list_size": len(LIST)},
       "for_fable_added": len(NEW), "a2_md_sha256": sha(mdb), "a2_plan_sha256": sha(pb)}
rb = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
for name, b in (("book_strategy_Rom.a2.md", mdb), ("strategy_plan_Rom.a2.json", pb), ("a2_reconciliation.json", rb)):
    assert b.count(b"\r") == 0
    with open(OUT / name, "xb") as fh:
        fh.write(b)
print(json.dumps({"applied": len(applied), "md": sha(mdb)[:12], "plan": sha(pb)[:12], "rec": sha(rb)[:12],
                  "c2_notes_key": bool(C2N)}))
