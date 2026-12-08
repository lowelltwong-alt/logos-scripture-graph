#!/usr/bin/env python3
"""Build one John primary-review brief and launch message (one lens on one cluster) from PRIMARY_BRIEF.template.md,
pins MEASURED from disk.

Ported 2026-12-07 from 1Cor/review/build_primary_launch.py. The lens design is John strategy section 11 (lens count 3):
two blind lanes on the spine and rows, LF (literary form and discourse, book order) and CR (cross-book and reception,
reverse order), plus the decorrelated ORIGINAL_LANGUAGE_OR_VERSIONAL lane OL, every lane on every cluster of
review_clusters.json, all on the FIXUP-4 applied rows. No controlling ruling sends questions to the primaries in John
(rulings r1-r3 name only the gate), so the questions are the strategy's own scrutiny targets that overlap the cluster,
copied by script from strategy_plan_John.json. Each lane reads its cluster's scoped extract first (owner direction
2026-12-06: token-efficient lanes on scoped extracts).
The script refuses: a cluster or lens the plan does not hold; an input whose digest differs from the plan's pin or the
extract's own source list; a brief or message that exists and differs (E-41, E-44); a brief that names another book
(E-65), carries another lane's OUT or any review, ruling, fix-up or CWO path (blindness), or does not name the execution
exactly once; a pin guard that is not CLEAR. It then runs _brief_pin_check.py and _launch_message_check.py.

usage: build_primary_launch.py --lane LF|CR|OL --cluster cNN [--dry-run]
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
BK = HERE.parent
SP = BK.parent
sys.path.insert(0, str(BK / "writer_lanes"))
sys.path.insert(0, str(BK / "phase0_lanes"))
from build_launch import MESSAGE, write_once, sha, LEDGER, M8, worker_block  # noqa: E402
from build_writer_launch import PINS as WRITER_PINS, OTHER_BOOK  # noqa: E402

SCR = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\7d39b8f3c29da5d9"
           r"\26cf239a-a933-471d-b666-1c084000cf2e\scratchpad")
ROWS_REL = "John/fixup/draft_rows_fixup4_applied.jsonl"
ROWS_SHA = "06b273e918598d9832c6b6cdfd3fc97c97e1a36241a3ce5eb69cd611a92e61c4"
PLAN_REL = "John/review_clusters.json"
EXTRACT_REL = "John/review/primaries/extracts/extract_%s.json"
WORK = "an independent primary review of candidate reading units (chunk rows) under one lens"
COPY = "COPY to OUT\\work and run tools only on the copy; read single lines by script, never the whole file into context"
TITLE = {"LF": "LITERARY FORM AND DISCOURSE (LF)", "CR": "CROSS-BOOK AND RECEPTION (CR)",
         "OL": "ORIGINAL LANGUAGE AND VERSIONAL (OL)"}
LENS = {
    "LF": (
        "Read in this order: your extract, TOOLKIT.md, the strategy whole (sections 1, 2, 5, 6, 7 and 8 and conventions "
        "C1, C2, C3, C7 and C8 in section 10 bear most), then your rows in book order. For every row:\n\n"
        "1. **The seam from both sides.** What closes the unit before and what opens this one: a transition formula "
        "(meta tauta, a festival or next-day clause; C1, which puts the formula in the row's first verse), a departure "
        "or place-closing clause, a narrator summary, an address shift. An onset-only argument is incomplete.\n"
        "2. **Speech extent (C2; section 8 item 4).** Where a row begins or ends inside or at the edge of a speech, is "
        "the extent decided by speaker, address, person and narrator clauses only? A boundary resting on WEB quotation "
        "marks is a finding.\n"
        "3. **Devices.** Every device the row names, against the formula hits in your extract (and "
        "`john_device_inventory.json` by script where you need more): a named device not there, or there and "
        "misdescribed, is a finding; so is a device in the row that bears on the seam and goes unweighed. Test C3 on "
        "every double-amen row start and C8 on every calendar-mention verse in the no-onset list.\n"
        "4. **Parents and endings.** No row straddles a parent seam (section 8 item 1); the parent seam's grade (section "
        "5 and 7) matches the text's signals; 20:30-31 and 21:24-25 are each one closing_statement row (C7).\n"
        "5. **Typing and confidence.** The unit_type against the section 6 vocabulary, granularity against over- and "
        "under-split, and the confidence against the evidence the row itself gives (section 7 grades A, B and C; a C "
        "seam records its rival). A confidence stronger than its stated evidence is a finding.\n"
        "6. **Quotations and register.** Every WEB quotation verbatim, sliced by script; register under section 8.\n\n"
        "Your challenges concern form, typing, confidence, quotation and register. A Greek byte claim you note only "
        "where a form claim depends on it."),
    "CR": (
        "Read in this order: your extract, strategy sections 4, 7 and 8 and conventions C4-C7 in section 10, TOOLKIT.md, "
        "then your rows **in REVERSE book order, from your cluster's last row to its first** (the LF lane reads in book "
        "order; a different reading order is part of what makes the two blind lanes two voices). For every row:\n\n"
        "1. **The seam from both sides, read backwards.** Starting from what the NEXT row opens with, ask whether this "
        "row's close is where the text closes the unit; then weigh its onset against the row before. Report what each "
        "side of the row's opening seam says.\n"
        "2. **Cross-book links.** Where a row's rationale, seam or typing rests on a scripture citation or fulfilment "
        "formula, an allusion, or a link to another book, is the link stated as a signal in John's own verses, sliced "
        "from the witnesses? Another book's division never drives a John seam. No other book's text is pinned, so a "
        "claim about another book's wording is tier ASSUMED and grounds a challenge only where the row presents it as "
        "measured or lets it move a seam.\n"
        "3. **Divided readings, neutrally (sections 4 and 8 items 6-7).** Where interpretive traditions divide on a "
        "reading the row touches (for example the PA, 5:3b-4, 1:18, 6:51-58, the 14:31 aporia, 15:26, 20:31, and the "
        "referent of 'the Jews' in each scene), is the division reported neutrally and attributed, never preferred, and "
        "never used to move or support a seam? Cross-tradition material is metadata in prose only.\n"
        "4. **Silent adoption.** Does the row's seam, typing, title or rationale adopt one tradition's reading as if it "
        "were neutral description?\n"
        "5. **The rival.** Is `strongest_rejected_alternative` a real rival, stated with the evidence for it, rather "
        "than a straw man? On a grade-C seam, is the rival recorded as section 7 requires?\n"
        "6. **Tier words (OW-18).** Every tier word in the row against what the row's own evidence can bear.\n\n"
        "Your knowledge of the traditions is not a pinned source. A claim about what a tradition holds is tier ASSUMED "
        "unless a pinned file states it. Your challenges concern seams read backwards, cross-book claims, neutrality, "
        "attribution, scope, the rival and tiers."),
    "OL": (
        "Read in this order: your extract, TOOLKIT.md, strategy sections 3 and 4 and conventions C4, C5, C6 and C9 in "
        "section 10, then for each row the RP and SBLGNT lines of its verses and of the neighbouring verses on each side "
        "of its seams (in your extract; byte tests against the witness files), then the row. For every row:\n\n"
        "1. **Splices.** Byte-collate every Greek string in every field against `John_rp.txt`, or `John_sbl.txt` for a "
        "disclosed reading, by script. A string that is not an exact substring of the line it cites is a high finding.\n"
        "2. **Witness differences (C4).** Where the row's argument quotes RP wording at a verse listed in "
        "`rp_sbl_differences`, compute both skeletons with `john_lib.skeleton()` and test whether the quoted words fall "
        "on a difference; if they do, the row must disclose the SBLGNT reading, and a quote that crosses an SBLGNT sign "
        "reaches only the skeleton tier. Check every claim of agreement the same way.\n"
        "3. **The seam in Greek, from both sides.** Name the connective, particle, vocative, formula or other Greek "
        "signal at the row's onset AND the close of the unit before it; say whether the Greek bears the seam, is "
        "neutral, or tells against it.\n"
        "4. **Marks in both directions.** Test every mark the row claims against `pmarks_John.json` (RP pilcrows, the "
        "three mid-verse RP pilcrows, SBLGNT signs), and every RP pilcrow or SBLGNT sign inside the row against what the "
        "row says. The SBLGNT double brackets at 7:53 and 8:11 are not counted as sign sites (gap G1). Never let one "
        "mark type stand for another.\n"
        "5. **Versional face.** Where a claim depends on where a WEB verse falls in the Greek (5:4, which SBLGNT does "
        "not print; the PA-alternate zones; any verse-face claim), check `web_greek_offset_map.json` and "
        "`web_greek_verse_check.json`. A WEB-only feature (footnote, quotation mark, paragraph) offered as Greek "
        "evidence is a finding.\n\n"
        "Your challenges concern the Greek evidence, the witnesses, the marks and the versional face. A literary-form "
        "claim you note only where the Greek contradicts it."),
}
KEEP = ["John/tools/TOOLKIT.md", "John/book_strategy_John.md", "John/strategy_plan_John.json", "John/John_rp.txt",
        "John/John_sbl.txt", "John/John_web_clean.txt", "John/pmarks_John.json", "John/tools/john_lib.py",
        "../greek_substrate/tools/greek_lib.py", "John/tools/check_tiling.py", "John/tools/run_validator_suite.py",
        "John/writer_lanes/_validate_writer_part_john.py", "campaign/grader_models.v1.json",
        "campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "../ERROR_PATTERN_LEDGER.v1.md"]
EXTRA = {"LF": ["John/john_device_inventory.json"], "CR": [],
         "OL": ["John/web_greek_offset_map.json", "John/web_greek_verse_check.json"]}
SCRIPT_ONLY = {"John/John_rp.txt", "John/John_sbl.txt", "John/John_web_clean.txt", "John/pmarks_John.json",
               "John/john_device_inventory.json"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--lane", required=True, choices=sorted(LENS))
    ap.add_argument("--cluster", required=True)
    ap.add_argument("--dry-run", action="store_true", help="write the rendered brief to SCR/dry_review/ only")
    a = ap.parse_args()
    if sha((SP / ROWS_REL).read_bytes()) != ROWS_SHA:
        raise SystemExit("REFUSED: %s digest differs from the round's pin" % ROWS_REL)
    plan = json.loads((SP / PLAN_REL).read_text(encoding="utf-8"))
    if plan["rows_file"] != {"path": ROWS_REL, "sha256": ROWS_SHA}:
        raise SystemExit("REFUSED: the cluster plan was built on other rows")
    if a.lane not in plan["lenses"]:
        raise SystemExit("REFUSED: the plan holds no lens %r" % a.lane)
    cl = {c["id"]: c for c in plan["clusters"]}
    if a.cluster not in cl:
        raise SystemExit("REFUSED: no cluster %r in the plan" % a.cluster)
    c = cl[a.cluster]
    ext_rel = EXTRACT_REL % a.cluster
    ext = json.loads((SP / ext_rel).read_text(encoding="utf-8"))
    for s in ext["sources"]:
        if sha((SP / s["path"]).read_bytes()) != s["sha256"]:
            raise SystemExit("REFUSED: extract source %s moved since the extract was built" % s["path"])
    if [r["row"]["decision_id"] for r in ext["rows"]] != c["row_ids"]:
        raise SystemExit("REFUSED: the extract's rows are not the cluster's rows")
    rows = [json.loads(x) for x in (SP / ROWS_REL).read_text(encoding="utf-8").splitlines() if x.strip()]
    ids = [r["decision_id"] for r in rows]
    i0, i1 = ids.index(c["row_ids"][0]), ids.index(c["row_ids"][-1])
    if ids[i0:i1 + 1] != c["row_ids"]:
        raise SystemExit("REFUSED: the cluster is not contiguous in the rows file")
    nb = ["%s (%s) before" % (ids[i0 - 1], rows[i0 - 1]["span"]) if i0 else "none before John.1.1",
          "%s (%s) after" % (ids[i1 + 1], rows[i1 + 1]["span"]) if i1 + 1 < len(ids) else "none after John.21.25"]
    sp_plan = json.loads((BK / "strategy_plan_John.json").read_text(encoding="utf-8"))
    disp = {t["target"]: t["disposition"] for t in sp_plan["scrutiny_targets"]}
    targets = "\n\n".join("**%s** (strategy section 7, disposition copied whole): %s" % (t, disp[t])
                          for t in c["scrutiny_targets"]) or "No scrutiny target overlaps your cluster: `target_answers` is `[]`."
    wp = {r: (u, w) for r, u, w in WRITER_PINS}
    pins = [(ext_rel, "READ whole, FIRST", "your cluster's scoped extract: a byte copy of your rows, their neighbours, "
             "the window's witness lines, marks and device hits"),
            (ROWS_REL, COPY, "THE ROWS UNDER REVIEW: the applied rows of record, %d rows" % len(ids)),
            (PLAN_REL, "READ", "the primary-round cluster plan; your cluster is %s" % a.cluster)]
    for rel in KEEP + EXTRA[a.lane]:
        if rel not in wp:
            raise SystemExit("REFUSED: %s is not a writer pin" % rel)
        use, what = wp[rel]
        if rel in SCRIPT_ONLY:
            use = "READ by script only (your extract holds the lines you need); byte tests run against this file"
        pins.append((rel, use, what))
    pins.append(("John/tools/citation_sweep.py", "RUN on a private copy in OUT\\work only (it prints JSON)",
                 "the Greek citation sweep: every Greek quote needs an rp: or sbl: ref in its field"))
    if len({r for r, _, _ in pins}) != len(pins):
        raise SystemExit("REFUSED: a pin is listed twice")
    tab = ["| input | sha256 |", "|---|---|"]
    uses = ["", "How you may use each input:", ""]
    for rel, use, what in pins:
        b = (SP / rel).resolve().read_bytes()
        win = "SP\\" + rel.replace("/", "\\")
        tab.append("| `%s` | `%s` |" % (win, sha(b)))
        uses.append("- `%s`: %s. %s." % (win, use, what[0].upper() + what[1:]))
    tag = "%s_%s" % (a.lane, a.cluster)
    attempt = "john_primary_%s_a1" % tag.lower()
    out = SCR / "john_prim" / tag
    deliverable = "final_%s_e1.json" % tag
    eff = worker_block(M8)
    tpl = (HERE / "PRIMARY_BRIEF.template.md").read_text(encoding="utf-8")
    fill = {"{{SP}}": str(SP), "{{OUT}}": str(out), "{{PINS}}": "\n".join(tab + uses), "{{ATTEMPT}}": attempt,
            "{{EXECUTION}}": attempt + "#e1", "{{DELIVERABLE}}": deliverable, "{{LANE}}": a.lane,
            "{{LANE_TITLE}}": TITLE[a.lane], "{{CLUSTER}}": a.cluster, "{{PART}}": c["part"], "{{SPAN}}": c["span"],
            "{{CLUSTER_N}}": str(c["rows"]), "{{ROW_IDS}}": "`, `".join(c["row_ids"]), "{{ROWS_SHA}}": ROWS_SHA,
            "{{ROWS_N}}": str(len(ids)), "{{N_CLUSTERS}}": str(len(cl)), "{{CLUSTER_RULE}}": plan["rule"],
            "{{NEIGHBOURS}}": "; ".join(nb), "{{EXTRACT}}": "SP\\" + ext_rel.replace("/", "\\"),
            "{{WINDOW}}": ext["window"], "{{TARGETS}}": targets, "{{LENS}}": LENS[a.lane], "{{BUDGET}}": "40",
            "{{EFFICIENCY}}": eff + "EFFICIENCY-OUT: %s\n" % out}
    body = tpl
    for k, v in fill.items():
        body = body.replace(k, v)
    if "{{" in body:
        raise SystemExit("REFUSED: an unfilled placeholder remains")
    if OTHER_BOOK.search(body):
        raise SystemExit("REFUSED: the brief names another book, %r (E-65)" % OTHER_BOOK.search(body).group(0))
    bad = ["john_controlling_agent_rulings", "john_controlling_agent_queue", "john_fixup", "BRIEF_S", "BRIEF_FX",
           "FIXUP-", "fixup\\fx", "fixup/fx", "cwo_john", "john_ctl", "john_s1", "john_s2", "john_s3", "john_s4",
           "john_fx", "draft_rows_fixup4_applied.manifest", "sent_message_", "launch_message_", "CYCLE_STATE"]
    bad += ["%s_%s" % (ln, ci) for ln in LENS for ci in cl if (ln, ci) != (a.lane, a.cluster)]
    hit = [x for x in bad if x in body]
    if hit:
        raise SystemExit("REFUSED: the brief carries %r (blindness)" % hit)
    e1 = "execution `%s#e1`." % attempt
    if body.count(e1) != 1 or body.count("#e1") != 1:
        raise SystemExit("REFUSED: the brief must name %s#e1 exactly once" % attempt)
    brief = HERE / "primaries" / ("PRIMARY_BRIEF_%s.md" % tag)
    if a.dry_run:
        dry = SCR / "dry_review" / brief.name
        dry.parent.mkdir(parents=True, exist_ok=True)
        dry.write_bytes(body.encode("utf-8"))
        print(json.dumps({"dry_run": str(dry), "sha256": sha(body.encode("utf-8")), "bytes": len(body.encode("utf-8")),
                          "pins": len(pins), "cluster": c["id"], "rows": c["rows"], "neighbours": nb,
                          "targets": c["scrutiny_targets"]}, ensure_ascii=False))
        return 0
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    run = lambda *x: subprocess.run([sys.executable, "-B", *x], cwd=str(SP), capture_output=True, text=True,  # noqa: E731
                                    encoding="utf-8", env=env)
    g = run("campaign/_inflight_pin_guard.py", "--book", "John", "--target", "John/review/primaries/" + brief.name)
    if json.loads(g.stdout).get("verdict") != "CLEAR":
        raise SystemExit("REFUSED: the pin guard is not CLEAR on %s" % brief.name)
    brief.parent.mkdir(exist_ok=True)
    write_once(brief, body.encode("utf-8"))
    bsha = sha(brief.read_bytes())
    msg = MESSAGE.format(ledger=str(LEDGER), brief=str(brief), sha=bsha, work=WORK, efficiency=eff, out=str(out))
    mfile = SCR / "john_review_msgs" / ("launch_message_P_%s.txt" % tag)
    mfile.parent.mkdir(parents=True, exist_ok=True)
    write_once(mfile, msg.encode("utf-8"))
    (out / "work").mkdir(parents=True, exist_ok=True)
    pc = run("campaign/_brief_pin_check.py", "--brief", str(brief))
    lm = run("campaign/_launch_message_check.py", "--book", "John", "--message", str(mfile))
    print(json.dumps({"lane": "P_" + tag, "attempt": attempt, "brief": brief.name, "brief_sha256": bsha,
                      "pins": len(pins), "message": str(mfile), "message_sha256": sha(mfile.read_bytes()),
                      "brief_pin_check": json.loads(pc.stdout)["verdict"],
                      "launch_message_check": json.loads(lm.stdout)["verdict"],
                      "launch_message_gaps": json.loads(lm.stdout)["gaps"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
