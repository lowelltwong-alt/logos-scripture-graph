"""Brief and launch message of the one judge on Luke 21:10-21:36. The judge is a fresh Fable run, never the Fable reader (R39). Role in the shared launch check: confirm, the only
role under which it lets Fable rule on a boundary the two readers differ on; the record calls it judge, never the confirm pass (R51). After Mark/review/build_ruling_launch.py. Create-only.
The owner's words on the judge come from owner_inputs/ and stand in their own paragraph after the standard one. review/HOLD_RULING.md has the history of the hold.
usage: build_ruling_launch.py --packet Luke/review/r1/ruling [--execution N] [--calls N] [--dry-run]"""
import argparse, json, os, re, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent; BK = HERE.parent; SP = BK.parent; sys.path[:0] = [str(BK / "writer_lanes"), str(SP / "campaign"), str(BK / "tools")]
import build_writer_launch as w  # noqa: E402
import _launch_message_check as lmc  # noqa: E402
OUTS = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv"); WORDS = OUTS / "words"; MODEL = lmc.FABLE; ROWS = "Luke/close/rows_final.v1.jsonl"
JUDGE = """JUDGE (this lane's own approval). The paragraph above is the campaign's standard text, and its nearest role name is "confirm". This lane is not the confirm pass: it is the one judge of two seams in Luke 21. The M8 coordinating session asked the owner: "%s" The owner's answer of 2026-12-21, verbatim: "%s" (%s). It is filed in %s; do not open that file."""
OWNER = "Luke/owner_inputs/fable_judge_approval.relayed.v1.json"
WORK = "ruling on two disputed divisions of the book, after dividing the stretch independently from the Greek and English text"


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--packet", required=True); ap.add_argument("--execution", type=int, default=1); ap.add_argument("--calls", type=int, default=40); ap.add_argument("--dry-run", action="store_true"); a = ap.parse_args()
    digest = lambda r: w.sha((SP / r).read_bytes()); win = lambda r: "SP\\" + r.replace("/", "\\"); att = "luke_ruling_a1"; tag = "" if a.execution == 1 else "_e%d" % a.execution; out = OUTS / ("ruling" + tag)  # noqa: E731
    T = json.loads((SP / a.packet / "todo.json").read_text(encoding="utf-8"))
    if T["rows_sha256"] != digest(ROWS): raise SystemExit("REFUSED: the packet was not made from %s" % ROWS)
    for f, h in T["files"].items():
        if digest(a.packet + "/" + f) != h: raise SystemExit("REFUSED: %s is not at its packet digest" % f)
    P = [(a.packet + "/RULING_rules.md", "READ whole, in step 1", "the book's general rules"), (a.packet + "/RULING_text.md", "READ whole, in step 2, before anything of the case", "the verses in three texts"),
         (a.packet + "/RULING_case.md", "READ whole, in step 3, after FIRST.json is written", "the case for a cut and for none at each seam"), (a.packet + "/RULING_rows.md", "READ whole, in step 6, after ANSWERS.json is written", "the three rows in full"),
         (a.packet + "/todo.json", "for assemble_ruling.py", "the two seams"), ("Luke/review/assemble_ruling.py", "RUN as named under FINISH", "the checker that writes ruling.json"), ("Luke/review/word_lookup.py", "RUN as named above", "the word lookup over the extracts listed after this table"),
         ("../BIBLE_CHUNKING_METHOD.v9.md", "READ the named lines only", "what a chunk is, and what licenses a boundary"), ("Luke/Luke_rp.txt", "READ by script if needed", "the RP text, verse by verse"), ("Luke/Luke_sbl.txt", "READ by script if needed", "the SBLGNT text"),
         ("Luke/Luke_web_clean.txt", "READ by script if needed", "the World English Bible"), ("Luke/tools/luke_lib.py", "IMPORT if you need it", "loads the three texts"), ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "READ whole", "the continuation contract the efficiency block names")]
    if (SP / "Luke/tools/greek_lib.py").is_file(): P.append(("Luke/tools/greek_lib.py", "used by luke_lib", "Greek helpers"))
    rows, uses = ["| input | sha256 |", "|---|---|"], ["", "How you may use each input:", ""]
    for rel, use, what in P: rows.append("| `%s` | `%s` |" % (win(rel), digest(rel))); uses.append("- `%s`: %s. %s." % (win(rel), use, what[0].upper() + what[1:]))
    rng = [lmc.ledger_range(w.M8, g) for g in ("OW-48", "OW-49")]
    uses.append("- `SP\\..\\ERROR_PATTERN_LEDGER.v1.md`: READ lines %d-%d and %d-%d only, if you wish to verify the grant. Other sessions append to its end while you work, so it carries no digest here; those lines do not change." % (*rng[0], *rng[1]))
    wj = json.loads((WORDS / "words.json").read_text(encoding="utf-8")); uses += ["", "The word extracts, outside SP. The lookup checks each digest when it opens the file:", "", "| file in `%s` | sha256 |" % WORDS, "|---|---|", "| `words.json` | `%s` |" % w.sha((WORDS / "words.json").read_bytes())]
    for e in wj["extracts"]:
        if w.sha((WORDS / e["file"]).read_bytes()) != e["sha256"]: raise SystemExit("REFUSED: %s is not at its digest" % e["file"])
        uses.append("| `%s` | `%s` |" % (e["file"], e["sha256"]))
    meth = (w.M8 / "BIBLE_CHUNKING_METHOD.v9.md").read_text(encoding="utf-8").split("\n"); s3, s5 = ([i for i, x in enumerate(meth, 1) if x.startswith(h)] for h in ("## 3. What a chunk is", "## 5. "))
    if len(s3) != 1 or len(s5) != 1: raise SystemExit("REFUSED: the method's §3 or §5 heading is not single")
    eff = w.worker_block(w.M8); fill = {"{{MODEL}}": MODEL, "{{ATTEMPT}}": att, "{{EXECUTION}}": "%s#e%d" % (att, a.execution), "{{EFFICIENCY}}": eff + "EFFICIENCY-OUT: %s\n" % out, "{{OUT}}": str(out), "{{SP}}": str(SP), "{{WORDS}}": str(WORDS),
                                        "{{PINS}}": "\n".join(rows + uses), "{{TODO}}": win(a.packet + "/todo.json"), "{{CALLS}}": str(a.calls), "{{METHOD_LINES}}": "%d-%d" % (s3[0], s5[0] - 1)}
    body = (HERE / "BRIEF_RULING.template.md").read_text(encoding="utf-8")
    for k, v in fill.items(): body = body.replace(k, v)
    if re.search(r"\{\{[A-Z_]+\}\}", body) or body.count("LANE-MODEL: ") != 1: raise SystemExit("REFUSED: an unfilled placeholder, or not one LANE-MODEL line")
    rep = {"role": "judge (launch check role: confirm)", "model": MODEL, "pins": len(P), "brief_bytes": len(body.encode("utf-8")), "out": str(out), "method_lines": fill["{{METHOD_LINES}}"]}; auth = lmc.authority_paragraph("Luke", w.M8, role="confirm", model=MODEL)
    ow = json.loads((SP / OWNER).read_text(encoding="utf-8")); auth += "\n\n" + JUDGE % (ow["question_verbatim"], ow["answer_verbatim"], ow["which_question"], win(OWNER))
    if a.dry_run: print(json.dumps({"dry_run": True, **rep})); return 0
    brief, msgf = HERE / ("BRIEF_RULING%s.md" % tag), HERE / ("launch_message_RULING%s.txt" % tag); w.write_once(brief, body.encode("utf-8")); b = w.sha(brief.read_bytes())
    w.write_once(msgf, w.MESSAGE.format(authority=auth, brief=str(brief), sha=b, work=WORK, efficiency=eff, out=str(out)).encode("utf-8"))
    r = subprocess.run([sys.executable, "-B", "campaign/_launch_message_check.py", "--book", "Luke", "--message", str(msgf), "--lane-model", MODEL], cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"))
    print(json.dumps({**rep, "brief_sha256": b, "message_sha256": w.sha(msgf.read_bytes()), "check": json.loads(r.stdout) if r.stdout.strip().startswith("{") else r.stdout[-300:] + r.stderr[-300:]}, ensure_ascii=False)); return 0


if __name__ == "__main__":
    sys.exit(main())
