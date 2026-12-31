"""Briefs and messages of the one judge on Acts, in two sittings (the parent's order of 2026-12-21: the judge divides a stretch first, from papers in small letters with no
rows, and then reads both cases, unnamed). The judge is a fresh Fable run, never the Fable reader (R39). Role in the shared launch check: confirm, the only role under which it
lets Fable rule on a boundary the two readers differ on; the record calls it judge, never the confirm pass (R51). After Luke/review/build_ruling_launch.py. Create-only.
Sitting 1: BRIEF_RULING.md and launch_message_RULING.txt (checked by the shared launch check). It pins only the method's lines, the rules, the text, todo_first.json and the
checker, so the judge cannot open the case before its division is frozen.
Sitting 2: BRIEF_RULING_part2.md and continue_message_RULING.txt, sent to the same judge when sitting 1 has landed. It pins the case, the rows, todo.json, the word lookup and
the editions. The owner's words on the judge come from owner_inputs/ and stand in their own paragraph after the standard one.
usage: build_ruling_launch.py --packet Acts/review/r1/ruling [--execution N] [--calls N] [--dry-run [--show DIR]]
ACTS_TRIAL_BK, ACTS_TRIAL_OWNER and ACTS_TRIAL_KIT (files not yet installed) are for a trial run from a copy only."""
import argparse, json, os, re, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent; BK = Path(os.environ.get("ACTS_TRIAL_BK") or HERE.parent); SP = BK.parent; sys.path[:0] = [str(BK / "writer_lanes"), str(SP / "campaign"), str(BK / "tools")]
import build_writer_launch as w  # noqa: E402
import _launch_message_check as lmc  # noqa: E402
OUTS = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_rv"); WORDS = OUTS / "words_t"; MODEL = lmc.FABLE; ROWS = "Acts/review/r1/reviewed_rows.jsonl"
JUDGE = """JUDGE (this lane's own approval). The paragraph above is the campaign's standard text, and its nearest role name is "confirm". This lane is not the confirm pass: it is the one judge of one disputed division in Acts. The M8 coordinating session asked the owner: "%s" The owner's answer of 2026-12-21, verbatim: "%s" (%s). It is filed in %s; do not open that file."""
OWNER = "Acts/owner_inputs/fable_judge_approval.relayed.v1.json"
WORK = "dividing a stretch of the book independently from the Greek and English text, and then ruling on one disputed division"
CONT = """SECOND SITTING of {att}. Your FIRST.json is frozen; never change it.
BRIEF: {brief} sha256 {sha}
First verify that this brief's sha256 equals the digest above. A mismatch is a hard stop: report it and stop. Then read it whole and execute it. It continues your first brief, which still binds you.
E-19: Never run any existence check, listing, glob or recursive search. Every path you need is written in the two briefs; open each by that exact path. State in your final message that you ran no listing and no glob.
"""


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--packet", required=True); ap.add_argument("--execution", type=int, default=1); ap.add_argument("--calls", type=int, default=30); ap.add_argument("--dry-run", action="store_true"); ap.add_argument("--show", help="with --dry-run: write the filled briefs and the message here, to be scanned"); a = ap.parse_args()
    kit = os.environ.get("ACTS_TRIAL_KIT"); src = lambda r: Path(kit) / r if kit and (Path(kit) / r).is_file() else SP / r; digest = lambda r: w.sha(src(r).read_bytes());  # noqa: E731
    win = lambda r: "SP\\" + r.replace("/", "\\"); att = "acts_ruling_a1"; tag = "" if a.execution == 1 else "_e%d" % a.execution; out = OUTS / ("ruling" + tag)  # noqa: E731
    T = json.loads((SP / a.packet / "todo.json").read_text(encoding="utf-8"))
    if T["rows_sha256"] != digest(ROWS): raise SystemExit("REFUSED: the packet was not made from %s" % ROWS)
    for f, h in T["files"].items():
        if digest(a.packet + "/" + f) != h: raise SystemExit("REFUSED: %s is not at its packet digest" % f)
    first = json.loads((SP / a.packet / "todo_first.json").read_text(encoding="utf-8"))
    if first["first_window"] != T["first_window"] or "seam" in json.dumps(first).replace("names the seam", ""): raise SystemExit("REFUSED: todo_first.json is not the stretch alone")
    fw = "Acts %s-%s" % tuple(re.sub(r"Acts\.(\d+)\.(\d+)", r"\1:\2", x) for x in T["first_window"])
    P1 = [(a.packet + "/RULING_rules.md", "READ whole, in step 1", "the book's general rules"), (a.packet + "/RULING_text.md", "READ whole, in step 2", "the verses in three texts, Greek in small letters"),
          (a.packet + "/todo_first.json", "for assemble_ruling.py; never open it", "the stretch"), ("Acts/review/assemble_ruling.py", "RUN as named in step 3", "the checker that freezes FIRST.json"),
          ("Acts/writer_lanes/run_py.sh", "RUN", "the one way to start a script"), ("../BIBLE_CHUNKING_METHOD.v9.md", "READ the named lines only", "what a chunk is, and what licenses a boundary"),
          ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "READ whole", "the continuation contract the efficiency block names")]
    P2 = [(a.packet + "/RULING_case.md", "READ whole, in step 4", "the seam, the case for a cut and for none"), (a.packet + "/RULING_rows.md", "READ whole, in step 6, after ANSWERS.json is written", "the rows in full"),
          (a.packet + "/todo.json", "for assemble_ruling.py", "the seam"), ("Acts/review/word_lookup.py", "RUN as named above", "the word lookup over the extracts listed after this table"),
          ("Acts/Acts_rp.txt", "READ by script if needed", "the RP text, verse by verse"), ("Acts/Acts_sbl.txt", "READ by script if needed", "the SBLGNT text"), ("Acts/Acts_web_clean.txt", "READ by script if needed", "the World English Bible"),
          ("Acts/tools/acts_lib.py", "IMPORT if you need it", "loads the three texts")]
    if (SP / "Acts/tools/greek_lib.py").is_file(): P2.append(("Acts/tools/greek_lib.py", "used by acts_lib", "Greek helpers"))
    def table(P):
        rows, uses = ["| input | sha256 |", "|---|---|"], ["", "How you may use each input:", ""]
        for rel, use, what in P: rows.append("| `%s` | `%s` |" % (win(rel), digest(rel))); uses.append("- `%s`: %s. %s." % (win(rel), use, what[0].upper() + what[1:]))
        return rows, uses
    r1, u1 = table(P1); r2, u2 = table(P2); rng = [lmc.ledger_range(w.M8, g) for g in ("OW-48", "OW-49")]
    u1.append("- `SP\\..\\ERROR_PATTERN_LEDGER.v1.md`: READ lines %d-%d and %d-%d only, if you wish to verify the grant. Other sessions append to its end while you work, so it carries no digest here; those lines do not change." % (*rng[0], *rng[1]))
    wj = json.loads((WORDS / "words.json").read_text(encoding="utf-8")); u2 += ["", "The word extracts, outside SP. The lookup checks each digest when it opens the file:", "", "| file in `%s` | sha256 |" % WORDS, "|---|---|", "| `words.json` | `%s` |" % w.sha((WORDS / "words.json").read_bytes())]
    for e in wj["extracts"]:
        if w.sha((WORDS / e["file"]).read_bytes()) != e["sha256"]: raise SystemExit("REFUSED: %s is not at its digest" % e["file"])
        u2.append("| `%s` | `%s` |" % (e["file"], e["sha256"]))
    meth = (w.M8 / "BIBLE_CHUNKING_METHOD.v9.md").read_text(encoding="utf-8").split("\n"); s3, s5 = ([i for i, x in enumerate(meth, 1) if x.startswith(h)] for h in ("## 3. What a chunk is", "## 5. "))
    if len(s3) != 1 or len(s5) != 1: raise SystemExit("REFUSED: the method's §3 or §5 heading is not single")
    eff = w.worker_block(w.M8); spf = str(SP).replace("\\", "/"); com = {"{{MODEL}}": MODEL, "{{ATTEMPT}}": att, "{{EXECUTION}}": "%s#e%d" % (att, a.execution), "{{OUT}}": str(out), "{{OUTF}}": str(out).replace("\\", "/"), "{{SP}}": str(SP), "{{SPF}}": spf, "{{WORDS}}": str(WORDS).replace("\\", "/"), "{{CALLS}}": str(a.calls)}
    f1 = dict(com, **{"{{EFFICIENCY}}": eff + "EFFICIENCY-OUT: %s\n" % out, "{{PINS}}": "\n".join(r1 + u1), "{{TODO1}}": "%s/%s/todo_first.json" % (spf, a.packet), "{{FIRST}}": fw, "{{METHOD_LINES}}": "%d-%d" % (s3[0], s5[0] - 1)})
    f2 = dict(com, **{"{{PINS}}": "\n".join(r2 + u2), "{{TODO}}": "%s/%s/todo.json" % (spf, a.packet)})
    bodies = []
    for tmpl, fill in (("BRIEF_RULING.template.md", f1), ("BRIEF_RULING_part2.template.md", f2)):
        body = (HERE / tmpl).read_text(encoding="utf-8")
        for k, v in fill.items(): body = body.replace(k, v)
        if re.search(r"\{\{[A-Z_0-9]+\}\}", body) or body.count("LANE-MODEL: ") != 1: raise SystemExit("REFUSED: an unfilled placeholder, or not one LANE-MODEL line, in %s" % tmpl)
        bodies.append(body)
    low = bodies[0].lower()
    for x in ("ruling_case", "ruling_rows", "todo.json", "21:39/", "/21:40", "m8-acts"):
        if x in low: raise SystemExit("REFUSED: the first brief names %s" % x)
    rep = {"role": "judge (launch check role: confirm)", "model": MODEL, "pins_first": len(P1), "pins_second": len(P2), "brief_bytes": [len(b.encode("utf-8")) for b in bodies], "out": str(out), "method_lines": f1["{{METHOD_LINES}}"]}
    auth = lmc.authority_paragraph("Acts", w.M8, role="confirm", model=MODEL); ow = json.loads(Path(os.environ.get("ACTS_TRIAL_OWNER") or SP / OWNER).read_text(encoding="utf-8")); auth += "\n\n" + JUDGE % (ow["question_verbatim"], ow["answer_verbatim"], ow["which_question"], win(OWNER))
    if a.dry_run:
        if a.show:
            for n, b in (("BRIEF_RULING.md", bodies[0]), ("BRIEF_RULING_part2.md", bodies[1]), ("launch_message_RULING.txt", w.MESSAGE.format(authority=auth, brief="(BRIEF)", sha="(SHA)", work=WORK, efficiency=eff, out=str(out)))): (Path(a.show) / n).write_text(b, encoding="utf-8", newline="\n")
        print(json.dumps({"dry_run": True, **rep})); return 0
    b1, b2, m1, m2 = HERE / ("BRIEF_RULING%s.md" % tag), HERE / ("BRIEF_RULING_part2%s.md" % tag), HERE / ("launch_message_RULING%s.txt" % tag), HERE / ("continue_message_RULING%s.txt" % tag)
    w.write_once(b1, bodies[0].encode("utf-8")); w.write_once(b2, bodies[1].encode("utf-8")); h1, h2 = w.sha(b1.read_bytes()), w.sha(b2.read_bytes())
    w.write_once(m1, w.MESSAGE.format(authority=auth, brief=str(b1), sha=h1, work=WORK, efficiency=eff, out=str(out)).encode("utf-8"))
    w.write_once(m2, CONT.format(att=att, brief=str(b2), sha=h2).encode("utf-8"))
    r = subprocess.run([sys.executable, "-B", "campaign/_launch_message_check.py", "--book", "Acts", "--message", str(m1), "--lane-model", MODEL], cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"))
    print(json.dumps({**rep, "brief_sha256": h1, "brief2_sha256": h2, "message_sha256": w.sha(m1.read_bytes()), "continue_sha256": w.sha(m2.read_bytes()), "check": json.loads(r.stdout) if r.stdout.strip().startswith("{") else r.stdout[-300:] + r.stderr[-300:]}, ensure_ascii=False)); return 0


if __name__ == "__main__":
    sys.exit(main())
