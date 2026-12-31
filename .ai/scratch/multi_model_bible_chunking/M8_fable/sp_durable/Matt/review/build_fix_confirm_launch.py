"""Build the brief and launch message of the one fix lane (Opus) or the one confirm lane (Sonnet) of Matthew's lean process.
Writes, create-only: Matt/review/BRIEF_<FIX|CONFIRM><tag>.md and launch_message_<FIX|CONFIRM><tag>.txt; --dry-run writes nothing.
fix needs --list (FIX_LIST.json, bound to the reviewed rows). confirm needs --packet (the folder mk_confirm_packet.py made,
under SP) and --final (the rows it was made from, under SP). Run it through guarded_run.py with the two files as targets.
usage: build_fix_confirm_launch.py --role fix --list REL | --role confirm --packet REL --final REL  [--execution N] [--calls N] [--dry-run]"""
import argparse, json, re, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent; BK = HERE.parent; SP = BK.parent; sys.path[:0] = [str(HERE), str(BK / "tools")]
import build_reader_launch as rd  # noqa: E402  (brings the writer builder as rd.w and the launch check as rd.lmc)
import matt_lib  # noqa: E402
w, lmc = rd.w, rd.lmc; MODEL = {"fix": lmc.OPUS, "confirm": lmc.SONNET}; ROWS = "Matt/review/%s/reviewed_rows.jsonl" % rd.ROUND
WORK = {"fix": "applying one numbered list of corrections to the candidate rows of the book and logging each one", "confirm": "checking every changed row and its neighbours against the Greek and English text and recording a pass or fail for each"}
RULES = "Matt/writer_lanes/BRIEF_W12.md"
win = lambda r: "SP\\" + r.replace("/", "\\")  # noqa: E731


def lines_between(rel, a, b):
    L = (SP / rel).read_text(encoding="utf-8").split("\n"); x, y = ([i for i, s in enumerate(L, 1) if s.startswith(h)] for h in (a, b))
    if len(x) != 1 or len(y) != 1: raise SystemExit("REFUSED: %s: %r or %r is not single" % (rel, a, b))
    return "%d-%d" % (x[0], y[0] - 1)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--role", required=True, choices=list(MODEL))
    for k in ("list", "packet", "final"): ap.add_argument("--" + k)
    ap.add_argument("--execution", type=int, default=1); ap.add_argument("--calls", type=int); ap.add_argument("--sitting", type=int); ap.add_argument("--dry-run", action="store_true"); ap.add_argument("--attempt", type=int, default=1); ap.add_argument("--before"); ap.add_argument("--template"); a = ap.parse_args(); ROWS = a.before or globals()["ROWS"]
    model, up = MODEL[a.role], a.role.upper(); C = "_C%d" % a.sitting if a.sitting else ""; att = "matt_%s%s_a%d" % (a.role, C, a.attempt); tag = C + ("" if a.attempt == 1 else "_a%d" % a.attempt) + ("" if a.execution == 1 else "_e%d" % a.execution); out = rd.OUTS / (a.role + tag); digest = lambda r: w.sha((SP / r).read_bytes())  # noqa: E731
    base = [x for x in w.PINS if re.fullmatch(r"Matt/(Matt_(rp|sbl|web_clean)\.txt|tools/(matt_lib|greek_lib)\.py)|\.\./greek_substrate/tools/greek_lib\.py", x[0])]; tools = [x for x in w.PINS if x[0].startswith("Matt/tools/") and x not in base]
    P = [("Matt/review/word_lookup.py", "RUN as named below", "the word lookup over the extracts listed after this table"), ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "READ whole", "the continuation contract the efficiency block names")]
    fill = {}
    if a.role == "fix":
        if not a.list: raise SystemExit("REFUSED: --role fix needs --list")
        lst = json.loads((SP / a.list).read_text(encoding="utf-8"))
        if lst.get("rows_sha256") != digest(ROWS) or lst.get("book") != "Matt": raise SystemExit("REFUSED: the list is not bound to %s" % ROWS)
        n = len([x for x in (SP / ROWS).read_text(encoding="utf-8").split("\n") if x]); P = [(a.list, "READ whole, first", "the numbered changes"), (ROWS, "READ the rows the list names and their neighbours; COPY to OUT", "the reviewed rows"), ("Matt/review/check_fix_pass.py", "RUN as named under SELF-CHECK", "the check that every change was asked for and every item answered"), ("Matt/review/r1/ruled_closures.v1.json", "READ", "the three closures that stand as rows of their own"), ("Matt/review/check_final_rows.py", "RUN as named under SELF-CHECK", "the writers' validator over all twelve parts"), ("Matt/writer_lanes/_validate_writer_part_matt.py", "started by check_final_rows.py; READ its opening text if a problem needs explaining", "the validator"),
            (RULES, "READ the named lines only", "the writing rules"), ("Matt/book_strategy_Matt.md", "READ §3 and §5 to §8", "Matthew's witness rules, parents, unit types, hard places and wording rules"), ("Matt/pmarks_Matt.json", "READ by script if needed", "the editions' paragraph marks and where they differ"), ("Matt/matt_device_inventory.json", "READ by script if needed", "the counted devices and the attribution lines")] + P + base + tools
        fill = {"{{N_ROWS}}": str(n), "{{BEFORE}}": win(ROWS), "{{N_ITEMS}}": str(len(lst["items"])), "{{LIST}}": win(a.list), "{{RULE_LINES}}": lines_between(RULES, "## CRITICAL BOOK FACTS", "## SELF-CHECK BEFORE"), "{{RANGE}}": "Matt.1.1-Matt.28.20", "{{CALLS}}": str(a.calls or 120)}
    else:
        if not (a.packet and a.final): raise SystemExit("REFUSED: --role confirm needs --packet and --final")
        todo = "todo_C%d.json" % a.sitting if a.sitting else "todo.json"; T = json.loads((SP / a.packet / todo).read_text(encoding="utf-8")); N_ALL = len(json.loads((SP / a.packet / "todo.json").read_text(encoding="utf-8"))["parts"])
        if T["rows_sha256"] != digest(a.final): raise SystemExit("REFUSED: the packet was not made from %s" % a.final)
        for f, h in T["files"].items():
            if digest(a.packet + "/" + f) != h: raise SystemExit("REFUSED: %s is not at its packet digest" % f)
        P = [(a.packet + "/" + f, ("READ whole, part %d, first" if f.endswith("text.md") else "NEVER open it here; open_part.py hands you part %d once your own division is saved") % p["part"], "the verses" if f.endswith("text.md") else "the changes asked for and the rows") for p in T["parts"] for f in p["files"]] + [(a.packet + "/" + todo, "for the two tools; NEVER open it, it names the edges of our rows", "the index of the packet"), (a.final, "for assemble_confirm.py; the packet shows every row you judge", "the final rows, as data"), ("Matt/review/open_part.py", "RUN as named under THE CHECK and FINISH", "it seals your own division and hands over the rows of a part"), ("Matt/review/assemble_confirm.py", "RUN as named under FINISH", "the checker that writes confirm.json"),
             ("../BIBLE_CHUNKING_METHOD.v9.md", "READ the named lines only", "what a chunk is, and what licenses a boundary"), ("Matt/book_strategy_Matt.md", "READ §3 only, after your own divisions of all parts are saved", "Matthew's witness rules")] + P + base
        ab = sorted(tuple(int(q) for q in str(x).split(".")[-2:]) for x in matt_lib.load_pmarks()["sbl_absent_verses"]); rows = [json.loads(x) for x in (SP / a.final).read_text(encoding="utf-8").split("\n") if x]
        sys.path.insert(0, str(w.M8 / "checks"))
        try: import lean_quality_check as lqc; lqc.WEB_ZIP = w.M8.parents[3] / "data/raw/bible/eng-web/usfm/eng-web_usfm.zip"; ends = [o["span"] for o in lqc.check_rows("Matt", rows)["open_ends"] if o["span"] in {r["span"] for r in rows if r["decision_id"] in T["judge_rows"]}]; es = ", ".join(ends) or "none"
        except ImportError: raise SystemExit("REFUSED: lean_quality_check.py is not importable; give its folder on PYTHONPATH")
        fill = {"{{FIRST_N}}": str(T["parts"][0]["part"]), "{{N_PARTS}}": str(len(T["parts"])), "{{FIRST}}": "%02d" % T["parts"][0]["part"], "{{LAST}}": "%02d" % T["parts"][-1]["part"], "{{SITTING}}": ("**Your share.** The packet has %d parts, read in %d sittings, each by a fresh reader. Yours is sitting %d, parts %d to %d. Do not open any other part.\n\n" % (N_ALL, T["sittings"], T["sitting"], T["parts"][0]["part"], T["parts"][-1]["part"])) if a.sitting and T["sittings"] > 1 else "", "{{TABLE}}": "Part %02d ends with a table of rows whose content did not change. Read it: do its spans follow one another in order?" % T["parts"][-1]["part"] if T["renumbered_rows"] else "", "{{TABLE_FLAG}}": "`renumbered_table_read` is true in the last file only, where the table stands." if T["renumbered_rows"] else "`renumbered_table_read` is false in each of your files: the table of moved rows is not in your parts.", "{{ANSWERS}}": " ".join("{{OUT}}\\A%02d.json" % p["part"] for p in T["parts"]), "{{N_JUDGE}}": str(len(T["judge_rows"])), "{{N_ITEMS}}": str(len(T["items"])), "{{TODO}}": win(a.packet + "/" + todo), "{{FINAL}}": win(a.final), "{{METHOD_LINES}}": lines_between("../BIBLE_CHUNKING_METHOD.v9.md", "## 3. What a chunk is", "## 5. "), "{{ABSENT}}": ", ".join("%d:%d" % x for x in ab[:-1]) + " and %d:%d" % ab[-1], "{{OPEN_ENDS}}": es, "{{CALLS}}": str(a.calls or 120)}
    rows_, uses, seen = ["| input | sha256 |", "|---|---|"], ["", "How you may use each input:", ""], set()
    for rel, use, what in P:
        if rel in seen: continue
        seen.add(rel); rows_.append("| `%s` | `%s` |" % (win(rel), digest(rel))); uses.append("- `%s`: %s. %s." % (win(rel), use.rstrip("."), what[0].upper() + what[1:]))
    rng = [lmc.ledger_range(w.M8, g) for g in ("OW-36", "OW-49")]
    uses.append("- `SP\\..\\ERROR_PATTERN_LEDGER.v1.md`: READ lines %d-%d and %d-%d only, if you wish to verify the grant. Other sessions append to its end while you work, so it carries no digest here; those lines do not change." % (*rng[0], *rng[1]))
    wj = json.loads((rd.WORDS / "words.json").read_text(encoding="utf-8")); uses += ["", "The word extracts, outside SP. The lookup checks each digest when it opens the file:", "", "| file in `%s` | sha256 |" % rd.WORDS, "|---|---|", "| `words.json` | `%s` |" % w.sha((rd.WORDS / "words.json").read_bytes())]
    for e in wj["extracts"]:
        if w.sha((rd.WORDS / e["file"]).read_bytes()) != e["sha256"]: raise SystemExit("REFUSED: %s is not at its digest" % e["file"])
        uses.append("| `%s` | `%s` |" % (e["file"], e["sha256"]))
    eff = w.worker_block(w.M8); fill.update({"{{MODEL}}": model, "{{ATTEMPT}}": att, "{{EXECUTION}}": "%s#e%d" % (att, a.execution), "{{EFFICIENCY}}": eff + "EFFICIENCY-OUT: %s\n" % out, "{{OUT}}": str(out), "{{SP}}": str(SP), "{{WORDS}}": str(rd.WORDS), "{{PINS}}": "\n".join(rows_ + uses)})
    body = (HERE / (a.template or "BRIEF_%s.template.md" % up)).read_text(encoding="utf-8")
    for k, v in fill.items(): body = body.replace(k, v)
    if re.search(r"\{\{[A-Z_]+\}\}", body) or body.count("LANE-MODEL: ") != 1: raise SystemExit("REFUSED: an unfilled placeholder, or not one LANE-MODEL line")
    rep = {"role": a.role, "model": model, "pins": len(seen), "brief_bytes": len(body.encode("utf-8")), "out": str(out), "lines": fill.get("{{RULE_LINES}}") or fill.get("{{METHOD_LINES}}")}
    lane = lmc.lane_sentence("Matt", a.role, model)
    if a.dry_run: print(json.dumps({"dry_run": True, **rep})); return 0
    brief, msgf = HERE / ("BRIEF_%s%s.md" % (up, tag)), HERE / ("launch_message_%s%s.txt" % (up, tag)); w.write_once(brief, body.encode("utf-8")); b = w.sha(brief.read_bytes())
    w.write_once(msgf, w.MESSAGE.format(ledger=str(w.LEDGER), lane=lane, brief=str(brief), sha=b, work=WORK[a.role], efficiency=eff, out=str(out)).encode("utf-8"))
    r = subprocess.run([sys.executable, "-B", "campaign/_launch_message_check.py", "--book", "Matt", "--message", str(msgf), "--lane-model", model], cwd=str(SP), capture_output=True, text=True, encoding="utf-8")
    print(json.dumps({**rep, "brief_sha256": b, "message_sha256": w.sha(msgf.read_bytes()), "check": json.loads(r.stdout)}, ensure_ascii=False)); return 0


if __name__ == "__main__":
    sys.exit(main())
