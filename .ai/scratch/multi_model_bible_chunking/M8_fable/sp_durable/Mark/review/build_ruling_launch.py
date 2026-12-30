"""Brief and launch message of the one Fable ruling on the boundaries Mark's two readers disagree about. The judge is a fresh Fable run,
never the Fable reader (ruling R39). Role in the launch check: confirm, where Fable "stays allowed for ruling where the two readers
disagree on a boundary". Create-only; run it through guarded_run.py with the brief and the message as targets.
From execution 2 on it uses the neutral packet and BRIEF_RULING.template.v2.md, and pins no strategy file and no owner words.
usage: build_ruling_launch.py --packet Mark/review/r1/ruling_e2 --execution 2 [--calls N] [--dry-run]"""
import argparse, json, os, re, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent; SP = HERE.parents[1]; sys.path.insert(0, str(HERE))
import build_fix_confirm_launch as fc  # noqa: E402
rd, w, lmc, win = fc.rd, fc.w, fc.lmc, fc.win; MODEL, ROWS = lmc.FABLE, fc.ROWS
WORK = "ruling on two disputed divisions of the book, after dividing both stretches independently from the Greek and English text"


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--packet", required=True); ap.add_argument("--execution", type=int, default=1); ap.add_argument("--calls", type=int, default=45); ap.add_argument("--dry-run", action="store_true"); a = ap.parse_args()
    digest = lambda r: w.sha((SP / r).read_bytes()); att = "mark_ruling_a1"; tag = "" if a.execution == 1 else "_e%d" % a.execution; out = rd.OUTS / ("ruling" + tag)  # noqa: E731
    T = json.loads((SP / a.packet / "todo.json").read_text(encoding="utf-8"))
    if T["rows_sha256"] != digest(ROWS): raise SystemExit("REFUSED: the packet was not made from %s" % ROWS)
    for f, h in T["files"].items():
        if digest(a.packet + "/" + f) != h: raise SystemExit("REFUSED: %s is not at its packet digest" % f)
    P = [(a.packet + "/RULING_text.md", "READ whole, before anything of the case", "the verses of both stretches"), (a.packet + "/RULING_case.md", "READ whole, after FIRST.json is written", "the rows, both positions and the parallels"), (a.packet + "/todo.json", "for assemble_ruling.py", "the two questions"), ("Mark/review/assemble_ruling.py", "RUN as named under FINISH", "the checker that writes ruling.json"),
         ("../BIBLE_CHUNKING_METHOD.v9.md", "READ the named lines only", "what a chunk is, and what licenses a boundary"), ("Mark/book_strategy_Mark.md", "READ §3 and §5 to §7", "Mark's witness rules, parents, unit types, ceilings and hard places"), ("Mark/review/word_lookup.py", "RUN as named below", "the word lookup over the extracts listed after this table"),
         ("Mark/owner_inputs/owner_words_2026-12-14.md", "READ if you wish", "the owner's own words on who decides"), ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "READ whole", "the continuation contract the efficiency block names")]
    if a.execution > 1:
        P = [x for x in P if x[0] not in ("Mark/book_strategy_Mark.md", "Mark/owner_inputs/owner_words_2026-12-14.md")]
        P = [(p, u, "both divisions of each place and the case for each") if p.endswith("RULING_case.md") else (p, u, k) for p, u, k in P]; P.insert(1, (a.packet + "/RULING_rules.md", "READ whole, first", "the book's general rules"))
    P += [x for x in w.PINS if re.fullmatch(r"Mark/(Mark_(rp|sbl|web_clean)\.txt|tools/(mark_lib|greek_lib)\.py)|\.\./greek_substrate/tools/greek_lib\.py", x[0])]
    rows, uses = ["| input | sha256 |", "|---|---|"], ["", "How you may use each input:", ""]
    for rel, use, what in P: rows.append("| `%s` | `%s` |" % (win(rel), digest(rel))); uses.append("- `%s`: %s. %s." % (win(rel), use.rstrip("."), what[0].upper() + what[1:]))
    rng = [lmc.ledger_range(w.M8, g) for g in ("OW-48", "OW-49")]
    uses.append("- `SP\\..\\ERROR_PATTERN_LEDGER.v1.md`: READ lines %d-%d and %d-%d only, if you wish to verify the grant. Other sessions append to its end while you work, so it carries no digest here; those lines do not change." % (*rng[0], *rng[1]))
    wj = json.loads((rd.WORDS / "words.json").read_text(encoding="utf-8")); uses += ["", "The word extracts, outside SP. The lookup checks each digest when it opens the file:", "", "| file in `%s` | sha256 |" % rd.WORDS, "|---|---|", "| `words.json` | `%s` |" % w.sha((rd.WORDS / "words.json").read_bytes())]
    for e in wj["extracts"]:
        if w.sha((rd.WORDS / e["file"]).read_bytes()) != e["sha256"]: raise SystemExit("REFUSED: %s is not at its digest" % e["file"])
        uses.append("| `%s` | `%s` |" % (e["file"], e["sha256"]))
    eff = w.worker_block(w.M8); fill = {"{{MODEL}}": MODEL, "{{ATTEMPT}}": att, "{{EXECUTION}}": "%s#e%d" % (att, a.execution), "{{EFFICIENCY}}": eff + "EFFICIENCY-OUT: %s\n" % out, "{{OUT}}": str(out), "{{SP}}": str(SP), "{{WORDS}}": str(rd.WORDS), "{{PINS}}": "\n".join(rows + uses), "{{TODO}}": win(a.packet + "/todo.json"), "{{CALLS}}": str(a.calls),
                                        "{{METHOD_LINES}}": fc.lines_between("../BIBLE_CHUNKING_METHOD.v9.md", "## 3. What a chunk is", "## 5. ")}
    body = (HERE / ("BRIEF_RULING.template.md" if a.execution == 1 else "BRIEF_RULING.template.v2.md")).read_text(encoding="utf-8")
    for k, v in fill.items(): body = body.replace(k, v)
    if re.search(r"\{\{[A-Z_]+\}\}", body) or body.count("LANE-MODEL: ") != 1: raise SystemExit("REFUSED: an unfilled placeholder, or not one LANE-MODEL line")
    rep = {"role": "confirm (ruling)", "model": MODEL, "pins": len(P), "brief_bytes": len(body.encode("utf-8")), "out": str(out), "lines": fill["{{METHOD_LINES}}"]}; auth = lmc.authority_paragraph("Mark", w.M8, role="confirm", model=MODEL)
    if a.dry_run: print(json.dumps({"dry_run": True, **rep})); return 0
    brief, msgf = HERE / ("BRIEF_RULING%s.md" % tag), HERE / ("launch_message_RULING%s.txt" % tag); w.write_once(brief, body.encode("utf-8")); b = w.sha(brief.read_bytes())
    w.write_once(msgf, w.MESSAGE.format(authority=auth, brief=str(brief), sha=b, work=WORK, efficiency=eff, out=str(out)).encode("utf-8"))
    r = subprocess.run([sys.executable, "-B", "campaign/_launch_message_check.py", "--book", "Mark", "--message", str(msgf), "--lane-model", MODEL], cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"))
    print(json.dumps({**rep, "brief_sha256": b, "message_sha256": w.sha(msgf.read_bytes()), "check": json.loads(r.stdout)}, ensure_ascii=False)); return 0


if __name__ == "__main__":
    sys.exit(main())
