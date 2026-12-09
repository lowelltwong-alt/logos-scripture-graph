"""Reconcile John book_strategy a1 into a2 from blind checks C1 and C2 (modelled on 1Cor a2_scripts/make_a2.py).
Exact corrections are count-asserted; judgement items carry the orchestrator's working answers (claude-opus-5-5,
grader_fallback, OW-25; no Fable call, OW-30) and each goes to for_fable_end_review. Every quotation line and every
opening-words cell is re-checked against the witness bytes. --dry writes to ./a2_dry; --install is create-only."""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
SPD = Path(r"C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable")
JD = SPD / "John"
SC = JD / "strategy_candidate"
MD1, PL1 = SC / "book_strategy_John.a1.md", SC / "strategy_plan_John.a1.json"
OUT_NAMES = ("book_strategy_John.a2.md", "strategy_plan_John.a2.json", "a2_reconciliation.json")
INSTALL = "--install" in sys.argv
OUT = SC if INSTALL else Path(__file__).resolve().parent / "a2_dry"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def load_tab(p):
    d = {}
    for ln in p.read_text(encoding="utf-8").splitlines():
        m = re.match(r"John\.(\d+)\.(\d+)\t(.*)$", ln)
        if m:
            d[(int(m.group(1)), int(m.group(2)))] = m.group(3)
    return d


def load_web(p):
    d, ch, cur, cont = {}, None, None, 0
    for ln in p.read_text(encoding="utf-8").splitlines():
        m = re.match(r"===== JOHN (\d+) =====$", ln)
        if m:
            ch, cur = int(m.group(1)), None
            continue
        m = re.match(r"\[v\] (\d+) (.*)$", ln)
        if m:
            cur = (ch, int(m.group(1)))
            d[cur] = m.group(2)
        elif ln.startswith("\u00b6 ") and cur:
            # a mid-verse WEB paragraph: joined with one space, used for substring checks only
            d[cur] += " " + ln[2:]
            cont += 1
        elif re.match(r" \|(nb|q1|q2|m) ", ln):
            # WEB poetry/format markers (never decide; G5): their text joins the verse for substring checks only
            if ln.split(" ", 2)[2].strip() and cur:
                d[cur] += " " + ln.split(" ", 2)[2]
                cont += 1
        else:
            assert ln.strip() in ("", "\u00b6"), ln[:60]
    return d, cont


RP, SBL = load_tab(JD / "John_rp.txt"), load_tab(JD / "John_sbl.txt")
WEB, WEB_CONT = load_web(JD / "John_web_clean.txt")
assert len(RP) == 879 and len(WEB) == 879 and len(SBL) == 878 and (5, 4) not in SBL, (len(RP), len(WEB), len(SBL))
meas = {"witness_verse_counts": {"RP": len(RP), "SBLGNT": len(SBL), "WEB": len(WEB)},
        "web_continuation_lines_joined": WEB_CONT}

mdb, plb = MD1.read_bytes(), PL1.read_bytes()
assert b"\r" not in mdb and b"\r" not in plb
md, plan = mdb.decode("utf-8"), json.loads(plb.decode("utf-8"))

# ---- C1/C2 exact corrections (verbatim from the check reports)
MD_EDITS = [
    ("C1 D1", "| It was the Feast of the Dedication at |", "| It was the Feast of the Dedication |"),
    ("C1 D2", "- WEB: No one has seen God at any time. The only born Son, who is in the bosom of the Father, has declared him.",
     "- WEB: No one has seen God at any time. The only born[fn] Son,[fn] who is in the bosom of the Father, has declared him."),
    ("C1 D3b", "A retrofit that reads shipped rows is an audit, not a lane.",
     "A retrofit that reads shipped rows is an audit, not a lane. Model downgrade: every role ran on claude-opus-5-5, "
     "recorded as grader_fallback (OW-25)."),
    ("C1 D4", "| EGO_EIMI_PREDICATE onset; 14:31 ends with a command to rise and go (aporia); no pilcrow; grade B |",
     "| 14:31 ends with a command to rise and go (aporia); the EGO_EIMI_PREDICATE saying at 15:1 is texture and "
     "corroborates only (§2); no pilcrow; grade B |"),
    ("C1 D5", "mark 2:13, 3:22, 4:1-4:4,", "mark 2:13, 4:1-4:4,"),
    ("C1 D6", "drives the 17:1 and 18:1 seams", "drives the 12:36/12:37, 16:33/17:1 and 17:26/18:1 seams"),
    ("C1 D7", "The seam evidence names text signals only; the pilcrow column is informative.",
     "The seam evidence names text signals; the RP pilcrow notes inside it are informative only and never decide."),
    ("C1 D8a", "MEASURED tallies (pmarks):", "EXTRACTED tallies (pmarks_John.json tally and lists):"),
    ("C2 D2", "disclosed_insertion (the PA rows)",
     "disclosed_pericope (the PA rows; the label takes no position on the passage's origin or canonicity)"),
    ("C2 D3a", "7:37-39 stays one row with the narrator aside at 7:39 (touto de eipen).",
     "7:37-39: whether the narrator aside at 7:39 (touto de eipen) stays in one row with 7:37-38 or stands as a "
     "narrator_comment row is the writer's to weigh, with the rival recorded."),
    ("C2 D4", "The 1:6-8 and 1:15 insertions are row candidates, decided by the change of subject (narrator on John), "
     "not by WEB paragraphing.",
     "The 1:6-8 and 1:15 insertions are row candidates, decided by the change of subject (narrator on John), not by "
     "WEB paragraphing. Where the Baptist's saying begun at 1:15 ends is contested (1:15 alone, or through 1:16-18, "
     "whose first-person plural may be the narrator's): disclosed, not decided; the rival extents are recorded for the "
     "writer."),
    ("C2 D5", "The parts in §9 sit inside this frame: no part crosses 12:50/13:1.",
     "The parts in §9 sit inside this frame: no part crosses 12:50/13:1. Evidence against, recorded: 12:23 already "
     "announces the hour before 13:1; chapters 11-12 are transitional (11:47-53 sets the plot); 20:30-31 speaks of the "
     "signs of the whole book, not of 13-20 alone. None of these moves a seam."),
    ("C2 D7a", "Tag every claim with its OW-18 tier;",
     "Tag every claim with its evidence tier (OW-18: MEASURED, EXTRACTED, TRANSCRIBED, REPORTED, INFERRED, ASSUMED, "
     "UNAVAILABLE);"),
    ("C2 D7b", "Write no dual and no MT-face token, and never write an SBLGNT token on 5:4.",
     "Write no dual and no Hebrew-Bible (MT) face token (John has none), and never write an SBLGNT token on 5:4."),
]
assert len(MD_EDITS) == 14

# ---- measurements behind the judgement answers (asserted on the witness bytes)
parask = sorted(cv for cv, t in RP.items() if "Παρασκευ" in t)
assert parask == [(19, 14), (19, 31), (19, 42)], parask
meas["rp_paraskeu_verses"] = ["%d:%d" % cv for cv in parask]
assert "αὕτη ἐστὶν ἡ μαρτυρία" in RP[(1, 19)] and "μεμαρτύρηκα" in RP[(1, 34)]
for cv in [(1, 29), (1, 35), (1, 43)]:
    assert RP[cv].startswith("Τῇ ἐπαύριον"), cv
assert "πάλιν" in RP[(1, 35)].split(",")[0] and "πάλιν" not in RP[(1, 29)] and "πάλιν" not in RP[(1, 43)]
assert "πρὸ ἓξ ἡμερῶν τοῦ Πάσχα" in RP[(12, 1)]
meas["rp_day_sequence"] = "1:29, 1:35, 1:43 open with the next-day formula; only 1:35 adds palin; 1:19 holds the " \
    "testimony formula and 1:34 the perfect of testify; 12:1 dates the arrival six days before the Passover"
npar = [len(p["parents"]) for p in plan["parts"]]
assert len(npar) == 9 and (min(npar), max(npar)) == (2, 7), npar
meas["parents_per_part"] = dict(zip([p["id"] for p in plan["parts"]], npar))

OLD_RULE = plan["cal_no_onset"]["rule"]
OLD_NO = plan["cal_no_onset"]["verses_web"]
assert OLD_NO == ["2:23", "4:45", "6:4", "7:2", "7:8", "7:10", "7:11", "11:56", "12:1", "13:29", "18:39", "19:14"]
OLD_CO = ["2:13", "5:1", "7:14", "7:37", "10:22", "11:55", "12:12", "12:20", "13:1", "18:28"]
NEW_NO, NEW_CO = OLD_NO + ["19:42"], OLD_CO + ["19:31"]
assert not set(NEW_NO) & set(NEW_CO) and len(set(NEW_NO + NEW_CO)) == len(NEW_NO + NEW_CO)
NEW_RULE = ("A calendar mention (Passover, a feast, the Dedication, the feast's middle or last day, the Preparation) "
            "opens a parent only as the narrator's time-setting clause at the head of a new scene; the onset driver "
            "named in §5 is that clause or a text signal beside it, and the calendar word alone never decides. A "
            "calendar mention inside speech, or one that only dates or explains an action inside a running scene, "
            "opens no parent; it may open a row only with its own independent text signal. 12:1 dates the arrival at "
            "Bethany inside the Passover frame that 11:55 opens, so it opens no parent; the rival seam 11:57/12:1 is "
            "recorded (C, §7).")

dev2 = [x for x in plan["device_review_items"] if x["section"] == "§2"]
assert len(dev2) == 6
DEV_PARA = ("\n\nDevice-inventory review items disposed in §2 (for Fable; the plan's device_review_items, copied by "
            "script at a2):\n\n" + "\n".join("- %s: %s" % (x["item"], x["disposition"]) for x in dev2))

J_EDITS = [
    ("C1 D3a", "Disclosure objects: the two CLOSING_STATEMENT pairs, the PA (7:53-8:11) and 5:4.",
     "Disclosure objects: the two CLOSING_STATEMENT pairs, the PA (7:53-8:11) and 5:4." + DEV_PARA),
    ("C1 D8b", "Speech-extent claims have no tool behind them yet (C2 and C9).",
     "Speech-extent claims have no tool behind them yet (C2 and C9). Tier note (a2, check C1 D8b): the MEASURED claims "
     "in §1 (geography counts), §3 (the 1:18 slices), §4 (5:3b-4 and the PA) and §7 (1:18; 1:3, 1:4 and 1:13; 6:69; "
     "15:26; 20:31) were measured by lane S's own scripts, whose outputs named above are not pinned inputs; read from "
     "this file they are REPORTED. Blind check C1 re-measured each value against the pinned witnesses and found it "
     "true."),
    ("C2 D1", "Calendar-onset decision (INFERRED rule; verse lists EXTRACTED from pascha_any, heorte_any and "
     "FESTIVAL): " + OLD_RULE,
     "Calendar-onset decision (INFERRED rule, restated at a2 from the text's practice after check C2 D1; verse lists "
     "EXTRACTED from pascha_any, heorte_any and FESTIVAL, with 19:31 and 19:42 added from a sweep of the RP witness for "
     "the Preparation stem, MEASURED at a2): " + NEW_RULE),
    ("C2 D1", "Calendar verses that open no parent under this rule: %s. Calendar verses that coincide with a parent "
     "onset (the driver is the signal named in §5, not the calendar word alone): %s." % (" ".join(OLD_NO),
                                                                                       " ".join(OLD_CO)),
     "Calendar verses that open no parent under this rule: %s. Calendar verses that coincide with a parent onset (the "
     "driver is the signal named in §5, not the calendar word alone): %s. Each calendar verse is listed once."
     % (" ".join(NEW_NO), " ".join(NEW_CO))),
    ("C2 D3b", "21:25 has an RP-only amen (EXTRACTED), disclosed.",
     "21:25 has an RP-only amen (EXTRACTED), disclosed. The class of the two endings (a closing_statement row inside "
     "its parent, or a parent seam of its own) is a working answer, not settled: the rival seams 20:29/20:30 and "
     "21:23/21:24 are recorded and go to Fable (check C2 D3b)."),
    ("C2 D6", "8:31 is a B seam (address shift only).",
     "8:31 is a B seam (address shift only). 1:29 and 1:43 open with the same next-day formula (te epaurion) as 1:35 "
     "but are not parent seams (a2, check C2 D6): 1:19-34 is one testimony, opened at 1:19 by the narrator's 'this is "
     "the testimony' and closed at 1:34 by the Baptist's perfect 'I have testified', so 1:29 is texture inside it; at "
     "1:35 the formula adds palin and the scene turns from the testimony to the disciples, which is the seam; 1:43 "
     "continues the gathering of disciples that 1:35 opens (MEASURED on RP at a2). The rivals 1:28/1:29 and 1:42/1:43 "
     "are recorded (C) and go to Fable."),
    ("C2 D8", "- W9: internal parent seam 20:18/20:19; internal parent seam 20:31/21:1; internal parent seam 21:14/21:15",
     "- W9: internal parent seam 20:18/20:19; internal parent seam 20:31/21:1; internal parent seam 21:14/21:15\n\n"
     "Part count (a2, check C2 D8): nine parts are kept. Parts follow the two-book frame (§1) and the setting blocks, "
     "not reviewer load alone. W7 (13:1-17:26) is the supper and farewell setting; a split at 15:1 would put a part "
     "seam on the 14:31 aporia, a B seam whose difficulty is disclosed, not resolved. W4 (7:1-8:59) is the "
     "Tabernacles block and holds the PA as its own parent (P17). Parents per part run from %d to %d (MEASURED from "
     "the plan at a2). The ten-part rival (W7 split at 14:31/15:1) is recorded and goes to Fable."
     % (min(npar), max(npar))),
]
VERSION_ANCHOR = "Every Greek or English quotation below is sliced by script from the pinned witness files; none is typed."
VERSION_NOTE = ("\n\nVersion a2 (orchestrator reconcile, 2026-11-04): a1 corrected by the 14 exact corrections of blind "
                "checks C1 and C2 and by the orchestrator's working answers on their six judgement items (claude-opus-5-5, "
                "grader_fallback, OW-25; no Fable call, OW-30), recorded in a2_reconciliation.json. Lane S wrote a1; "
                "the text a2 adds is the orchestrator's. Every quotation line and opening-words cell was re-checked "
                "against the witness bytes by the a2 script.")

edits_log = []
for d, f, r in MD_EDITS + J_EDITS + [("version", VERSION_ANCHOR, VERSION_ANCHOR + VERSION_NOTE)]:
    n = md.count(f)
    assert n == 1, (d, n, f[:60])
    md = md.replace(f, r)
    edits_log.append({"defect": d, "file": "md", "find_sha12": sha(f.encode())[:12], "count": 1})

# ---- plan edits: mirror any exact find that sits in exactly one plan string; then the judgement fields
def walk(o, fn):
    if isinstance(o, dict):
        return {k: walk(v, fn) for k, v in o.items()}
    if isinstance(o, list):
        return [walk(v, fn) for v in o]
    return fn(o) if isinstance(o, str) else o


ptxt = json.dumps(plan, ensure_ascii=False)
for d, f, r in MD_EDITS:
    hits = []
    walk(plan, lambda s: hits.append(s) if f in s else None)
    assert sum(s.count(f) for s in hits) <= 1, (d, len(hits))
    if hits:
        plan = walk(plan, lambda s: s.replace(f, r))
        edits_log.append({"defect": d, "file": "plan", "mirror_of_md_edit": True, "count": 1})
plan["cal_no_onset"] = {"rule": NEW_RULE, "verses_web": NEW_NO}
edits_log.append({"defect": "C2 D1", "file": "plan", "field": "cal_no_onset", "count": 1})
it = plan["for_fable_end_review"][4]
assert it["question"] == "Is the calendar no-onset rule right?" and it["working_answer"] == OLD_RULE
it["working_answer"] = NEW_RULE + " (Restated at a2 after check C2 D1: 19:31 joins the coinciding list, 19:42 the " \
    "no-onset list.)"
it["evidence"] += "; C2 D1; RP Preparation-stem sweep (a2)"
edits_log.append({"defect": "C2 D1", "file": "plan", "field": "for_fable_end_review[4]", "count": 1})
NEW_FABLE = [
    {"question": "Are the two endings (20:30-31, 21:24-25) closing_statement rows inside their parents, or parent "
                 "seams of their own?",
     "working_answer": "Rows (orchestrator at a2, check C2 D3b); the rival seams 20:29/20:30 and 21:23/21:24 are "
                       "recorded.",
     "evidence": "§7 target 20-21; hardness boundary_risk; C2 D3b"},
    {"question": "Do 1:29 and 1:43 (te epaurion) stay inside P02 and P03?",
     "working_answer": "Yes (orchestrator at a2, check C2 D6): 1:19-34 is one testimony framed at 1:19 and 1:34; 1:35 "
                       "adds palin and turns to the disciples; 1:43 continues that gathering. Rivals 1:28/1:29 and "
                       "1:42/1:43 recorded (C).",
     "evidence": "RP 1:19, 1:29, 1:34, 1:35, 1:43 (asserted by the a2 script); §7 own finds; C2 D6"},
    {"question": "Nine parts, or ten with W7 split at 14:31/15:1?",
     "working_answer": "Nine (orchestrator at a2, check C2 D8): parts follow the setting blocks; W7 is one supper and "
                       "farewell setting and a split would sit on the 14:31 aporia; the ten-part rival is recorded.",
     "evidence": "§9 part count; C2 D8"},
    {"question": "The a2 adjudications of six judgement defects (C1 D3a, C1 D8b, C2 D1, C2 D3b, C2 D6, C2 D8)",
     "working_answer": "Made by the orchestrator (claude-opus-5-5, grader_fallback, OW-25) without a Fable call "
                       "(OW-30); each is recorded with its options in a2_reconciliation.json.",
     "evidence": "a2_reconciliation.json; review_C1/strategy_check_c1.json; review_C2/strategy_check_c2.json"},
]
plan["for_fable_end_review"] += NEW_FABLE
edits_log.append({"defect": "C2 D3b, C2 D6, C2 D8, adjudication record", "file": "plan",
                  "field": "for_fable_end_review (+4)", "count": 4})

# ---- quotation re-check on the a2 text
unresolved = []
POOL = {"RP": RP, "SBLGNT": SBL, "WEB": WEB}
nq = 0
for ln in md.splitlines():
    m = re.match(r"- (RP|SBLGNT|WEB): (.+)$", ln)
    if m:
        nq += 1
        if not any(m.group(2) in t for t in POOL[m.group(1)].values()):
            unresolved.append({"kind": "quotation_line", "witness": m.group(1), "text": m.group(2)[:80]})
order = sorted(RP)
nc = 0
for ln in md.splitlines():
    m = re.match(r"^\| (P\d\d) \| (\d+):(\d+)-\d+:\d+ \| \d+ \| (.*?) \| (.*?) \| (.*?) \|", ln)
    if not m:
        continue
    nc += 1
    cv = (int(m.group(2)), int(m.group(3)))
    webw, rpend, rpopen = m.group(4), m.group(5), m.group(6)
    if not WEB[cv].startswith(webw):
        unresolved.append({"kind": "web_open_cell", "parent": m.group(1), "text": webw})
    if not RP[cv].startswith(rpopen):
        unresolved.append({"kind": "rp_open_cell", "parent": m.group(1), "text": rpopen})
    i = order.index(cv)
    if (rpend != "-" or i != 0) and not (i > 0 and RP[order[i - 1]].endswith(rpend)):
        unresolved.append({"kind": "rp_prev_end_cell", "parent": m.group(1), "text": rpend})
assert md.count('"') == 0
meas["quote_recheck"] = {"quotation_lines": nq, "parent_rows": nc, "unresolved": len(unresolved)}
assert nq >= 3 and nc == len(plan["parents"]), (nq, nc, len(plan["parents"]))

mdo = md.encode("utf-8")
plo = (json.dumps(plan, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
ADJ = [
    {"defect": "C1 D3a", "chosen": "option 1", "answer": "the six §2 device_review_items dispositions copied by script "
     "into md §2 after the disclosure-objects sentence"},
    {"defect": "C1 D8b", "chosen": "option 2 (retier)", "answer": "lane S's MEASURED claims retiered to REPORTED as read "
     "from this file, with C1's re-measurement noted; no script sha can be named because S's scripts are not pinned"},
    {"defect": "C2 D1", "chosen": "option 1, with 12:1 argued", "answer": "rule restated from the text's practice; 19:31 "
     "to the coinciding list, 19:42 to the no-onset list (RP Preparation sweep); 12:1 stays no-onset inside the 11:55 "
     "frame with the rival 11:57/12:1 recorded"},
    {"defect": "C2 D3b", "chosen": "option 1", "answer": "endings' class to Fable with the rival seams recorded"},
    {"defect": "C2 D6", "chosen": "option 2", "answer": "1:29 and 1:43 stay inside P02 and P03, argued in §7, rivals "
     "recorded (C), to Fable"},
    {"defect": "C2 D8", "chosen": "option 2", "answer": "nine parts kept with a §9 justification; the ten-part rival "
     "recorded, to Fable"},
]
rec = {"from": {"md": MD1.name, "md_sha256": sha(mdb), "plan": PL1.name, "plan_sha256": sha(plb)},
       "to": {"md": OUT_NAMES[0], "md_sha256": sha(mdo), "plan": OUT_NAMES[1], "plan_sha256": sha(plo)},
       "adjudication": {"by": "orchestrator, claude-opus-5-5, grader_fallback (OW-25); no Fable call (OW-30)",
                        "exact_corrections": [d for d, _, _ in MD_EDITS], "judgements": ADJ},
       "measurements": meas, "unresolved_quote_checks": unresolved, "edits": edits_log}
reo = (json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
print(json.dumps({"from_md": sha(mdb)[:12], "to_md": sha(mdo)[:12], "to_plan": sha(plo)[:12], "rec": sha(reo)[:12],
                  "measurements": meas, "unresolved": unresolved, "edits": len(edits_log)}, ensure_ascii=False))
if INSTALL and unresolved:
    raise SystemExit("REFUSED: unresolved quote checks")
OUT.mkdir(exist_ok=True)
for n, b in zip(OUT_NAMES, (mdo, plo, reo)):
    if INSTALL:
        with open(OUT / n, "xb") as fh:
            fh.write(b)
    else:
        (OUT / n).write_bytes(b)
print("WRITTEN", OUT)
