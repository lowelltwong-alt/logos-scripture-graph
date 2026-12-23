"""Build the brief and launch message of one blind full-read reader (OW-49). Both readers get one template and the same
packets; the two briefs differ in the model, the attempt id and the OUT path, and, since the Fable reader's second execution,
in one duty: it names the words it checked on every row (ordered after the Sonnet reader landed with two word lookups).
Writes, create-only: Mark/review/BRIEF_READER_<F|S>.md and launch_message_READER_<F|S>.txt. --dry-run writes nothing.
The message form, the efficiency block and write_once come from writer_lanes/build_writer_launch.py; the authority
paragraph from the launch check, with role reader. Run it through guarded_run.py with the two files as targets.
usage: build_reader_launch.py --reader F|S [--execution N] [--dry-run]"""
import argparse, json, os, re, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent; BK = HERE.parent; SP = BK.parent
sys.path[:0] = [str(BK / "writer_lanes"), str(SP / "campaign"), str(BK / "tools")]
import build_writer_launch as w  # noqa: E402
import _launch_message_check as lmc  # noqa: E402
import mark_lib  # noqa: E402
MODEL = {"F": lmc.FABLE, "S": lmc.SONNET}
OUTS = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\811667503927\scratchpad\mark_rv")
WORK = "reading every candidate row of the book against the Greek and English text and recording a keep or change verdict for each"
ROUND = "r1"
CHECK = """
**Show what you checked, on every row.** Each verdict, keep or change, carries `checked`: one entry or more, each naming a
statement the row makes, the verse you opened to test it, and the words there that bear it out or refute it. Test the
statement the boundary leans on most. Where that is a count, a parsing or a word's meaning, use the word lookup and say in
`claim` what it showed. Copy the words as the packet or the lookup prints them. The assembler refuses words that do not stand
in that verse, and a row whose every `ref` lies more than one verse outside it. Do this while you judge the row, not after.
"""
CHECK_KEY = ',\n           "checked": [{"claim": "<the statement tested, and what you found>", "ref": "C:V", "words": "<its words>"}]'
WORDS = OUTS / "words"   # the per-packet word extracts, the same bytes for both readers (mk_reader_words.py)


def pins():
    man = json.loads((HERE / ROUND / "packets" / "packets.json").read_text(encoding="utf-8")); p = []
    for k in man["packets"]:
        for q, use in (("text", "READ whole, before the rows of this packet"), ("rows_md", "READ whole, after your own seams are written")):
            f = "Mark/review/%s/packets/%s" % (ROUND, k[q]["file"])
            if w.sha((SP / f).read_bytes()) != k[q]["sha256"]: raise SystemExit("REFUSED: %s is not at its packet digest" % f)
            p.append((f, use, "Mark %s, %d rows" % (k["range"], k["rows"])))
    base = "Mark/review/%s/" % ROUND
    p += [(base + "packets/packets.json", "for assemble_review.py", "the packet list"), (base + "reviewed_rows.jsonl", "for assemble_review.py; the packets show every row", "the rows under review, as data"),
          ("Mark/review/word_lookup.py", "RUN as named below", "the word lookup over the extracts listed after this table"),
          ("Mark/review/assemble_review.py", "RUN as named below", "the checker that writes your review.json"),
          ("../BIBLE_CHUNKING_METHOD.v9.md", "READ the named lines only", "what a chunk is, and what licenses a boundary"),
          ("Mark/book_strategy_Mark.md", "READ §3 and §5 to §7, after your first seams", "Mark's witness rules, parents, unit types, ceilings and hard places"),
          ("Mark/owner_inputs/owner_words_2026-12-14.md", "READ if you wish", "the owner's own words on this review and on 16:9-20"),
          ("Mark/pmarks_Mark.json", "READ by script if needed", "the editions' paragraph marks and where they differ")]
    have = {x[0] for x in p}
    p += [x for x in w.PINS if x[0] not in have and (re.fullmatch(r"Mark/(Mark_(rp|sbl|web_clean)\.txt|tools/(mark_lib|greek_lib)\.py)", x[0]))]
    rng = {g: lmc.ledger_range(w.M8, g) for g in ("OW-48", "OW-49")}
    p += [("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "READ whole", "the continuation contract the efficiency block names")]
    led = "- `SP\\..\\ERROR_PATTERN_LEDGER.v1.md`: READ lines %d-%d and %d-%d only, if you wish to verify the grant. Other sessions append to its end while you read, so it carries no digest here; those lines do not change." % (*rng["OW-48"], *rng["OW-49"])
    return man, p, led


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--reader", required=True, choices=list(MODEL)); ap.add_argument("--execution", type=int, default=1); ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(); model, att = MODEL[a.reader], "mark_reader_%s_a1" % a.reader; tag = a.reader + ("" if a.execution == 1 else "_e%d" % a.execution); out = OUTS / ("reader_" + tag)
    man, P, led = pins(); rows, uses = ["| input | sha256 |", "|---|---|"], ["", "How you may use each input:", ""]
    for rel, use, what in P:
        win = "SP\\" + rel.replace("/", "\\"); rows.append("| `%s` | `%s` |" % (win, w.sha((SP / rel).read_bytes()))); uses.append("- `%s`: %s. %s." % (win, use, what[0].upper() + what[1:]))
    uses.append(led)
    wj = json.loads((WORDS / "words.json").read_text(encoding="utf-8"))
    if [tuple(int(q) for q in re.findall(r"\d+", e["range"])) for e in wj["extracts"]] != [tuple(int(q) for q in re.findall(r"\d+", k["range"])) for k in man["packets"]]: raise SystemExit("REFUSED: the word extracts do not cover the packets' ranges")
    uses += ["", "The word extracts, outside SP. The lookup checks each digest when it opens the file:", "", "| file in `%s` | sha256 |" % WORDS, "|---|---|", "| `words.json` | `%s` |" % w.sha((WORDS / "words.json").read_bytes())]
    for e in wj["extracts"]:
        if w.sha((WORDS / e["file"]).read_bytes()) != e["sha256"]: raise SystemExit("REFUSED: %s is not at its digest" % e["file"])
        uses.append("| `%s` | `%s` |" % (e["file"], e["sha256"]))
    meth = (w.M8 / "BIBLE_CHUNKING_METHOD.v9.md").read_text(encoding="utf-8").split("\n"); s3, s5 = ([i for i, x in enumerate(meth, 1) if x.startswith(h)] for h in ("## 3. What a chunk is", "## 5. "))
    if len(s3) != 1 or len(s5) != 1: raise SystemExit("REFUSED: the method's §3 or §5 heading is not single")
    ab = sorted(tuple(int(q) for q in str(x).split(".")[-2:]) for x in mark_lib.load_pmarks()["sbl_absent_verses"])
    eff = w.worker_block(w.M8)
    fill = {"{{MODEL}}": model, "{{N_ROWS}}": str(man["rows"]), "{{ATTEMPT}}": att, "{{EXECUTION}}": "%s#e%d" % (att, a.execution), "{{SOURCE_CHECK}}": CHECK if a.reader == "F" else "", "{{CHECK_KEY}}": CHECK_KEY if a.reader == "F" else "", "{{ASSEMBLE_FLAG}}": " --need-checked" if a.reader == "F" else "",
            "{{EFFICIENCY}}": eff + "EFFICIENCY-OUT: %s\n" % out, "{{OUT}}": str(out), "{{SP}}": str(SP),
            "{{PINS}}": "\n".join(rows + uses), "{{METHOD_LINES}}": "%d-%d" % (s3[0], s5[0] - 1), "{{LAST}}": "%02d" % len(man["packets"]), "{{ABSENT}}": ", ".join("%d:%d" % x for x in ab[:-1]) + " and %d:%d" % ab[-1], "{{CALLS}}": "130", "{{WORDS}}": str(WORDS), "{{WORDS_MB}}": str(round(sum(e["bytes"] for e in wj["extracts"]) / 1e6))}
    body = (HERE / "BRIEF_READER.template.md").read_text(encoding="utf-8")
    for k, v in fill.items(): body = body.replace(k, v)
    if "{{" in body or body.count("LANE-MODEL: ") != 1: raise SystemExit("REFUSED: an unfilled placeholder, or not one LANE-MODEL line")
    rep = {"reader": a.reader, "model": model, "rows": man["rows"], "packets": len(man["packets"]), "pins": len(P), "brief_bytes": len(body.encode("utf-8")), "out": str(out)}
    if a.dry_run: print(json.dumps({"dry_run": True, **rep})); return 0
    brief, msgf = HERE / ("BRIEF_READER_%s.md" % tag), HERE / ("launch_message_READER_%s.txt" % tag)
    w.write_once(brief, body.encode("utf-8")); b = w.sha(brief.read_bytes())
    w.write_once(msgf, w.MESSAGE.format(authority=lmc.authority_paragraph("Mark", w.M8, role="reader", model=model), brief=str(brief), sha=b, work=WORK, efficiency=eff, out=str(out)).encode("utf-8"))
    r = subprocess.run([sys.executable, "-B", "campaign/_launch_message_check.py", "--book", "Mark", "--message", str(msgf), "--lane-model", model], cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"))
    print(json.dumps({**rep, "brief_sha256": b, "message_sha256": w.sha(msgf.read_bytes()), "check": json.loads(r.stdout)}, ensure_ascii=False)); return 0


if __name__ == "__main__":
    sys.exit(main())
