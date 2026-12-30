"""Build the brief and launch message of one sitting of one blind full-read reader of Luke (OW-49). Ported from Mark's builder.
Two readers (S = Sonnet, F = Fable), three sittings each; one template and the same packets for both, so a sitting's two briefs differ
only in the model, the attempt id and the OUT path.
Writes, create-only: Luke/review/BRIEF_READER_<lane>.md and launch_message_READER_<lane>.txt. --dry-run writes nothing.
The message form, the efficiency block and write_once come from writer_lanes/build_writer_launch.py; the authority paragraph from the
shared launch check, with role reader.
Version 2 (mk_v2.py): F1 and F2 also take a join packet, and lane J (Sonnet) reads the two joins alone.
usage: build_reader_launch.v2.py --lane J|F1|F2|F3 [--execution N] [--dry-run]"""
import argparse, json, os, re, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent; BK = HERE.parent; SP = BK.parent
sys.path[:0] = [str(BK / "writer_lanes"), str(SP / "campaign"), str(BK / "tools")]
import build_writer_launch as w  # noqa: E402
import _launch_message_check as lmc  # noqa: E402
import luke_lib  # noqa: E402
MODEL = {"F": lmc.FABLE, "S": lmc.SONNET}; SITTING = {"1": (1, 4), "2": (5, 8), "3": (9, 11)}; JOIN = {"J": [91, 92], "F1": [91], "F2": [92], "F3": []}
OUTS = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\194988909763\scratchpad\luke_rv"); WORDS = OUTS / "words"
WORK = "reading candidate rows of the book against the Greek and English text and recording a keep or change verdict for each"
ROUND = "r1"


def pins(lane, lo, hi):
    man = json.loads((HERE / ROUND / "packets" / "packets.json").read_text(encoding="utf-8")); mine = [k for k in man["packets"] if lo <= k["n"] <= hi and lane != "J"]; p = []
    jm = json.loads((HERE / ROUND / "joins/packets/packets.json").read_text(encoding="utf-8")); mine += [dict(k, dir="joins/packets") for k in jm["packets"] if k["n"] in JOIN[lane]]
    if jm["taken_from_sha256"] != man["rows_file_sha256"]: raise SystemExit("REFUSED: the join packets were built from other rows")
    for q, use in (("text", "READ whole in step 2"), ("rows_md", "READ whole in step 4, and not before")):
        for k in mine:
            f = "Luke/review/%s/%s/%s" % (ROUND, k.get("dir", "packets"), k[q]["file"])
            if w.sha((SP / f).read_bytes()) != k[q]["sha256"]: raise SystemExit("REFUSED: %s is not at its packet digest" % f)
            p.append((f, use, "Luke %s, %d rows" % (k["range"], k["rows"])))
    if w.sha((HERE / ROUND / "reviewed_rows.jsonl").read_bytes()) != man["rows_file_sha256"]: raise SystemExit("REFUSED: the packets were built from other rows")
    base = "Luke/review/%s/" % ROUND
    if JOIN[lane]: p += [(base + "joins/packets/packets.json", "for assemble_review.v2.py", "the list of the packets numbered 91 and 92"), (base + "joins/reviewed_rows.jsonl", "for assemble_review.v2.py; never open it", "the rows of packets 91 and 92, as data")]
    p += [(base + "packets/packets.json", "for assemble_review.py", "the packet list"), (base + "reviewed_rows.jsonl", "for assemble_review.py; never open it, the packets show every row of your sitting", "the rows under review, as data"),
          ("Luke/review/word_lookup.py", "RUN as named above", "the word lookup over the extracts listed after this table"),
          ("Luke/review/assemble_review.v2.py", "RUN as named below", "the checker that writes your review file"),
          ("../BIBLE_CHUNKING_METHOD.v9.md", "READ the named lines only", "what a chunk is, and what licenses a boundary"),
          ("Luke/book_strategy_Luke.md", "READ §3 and §5 to §7 in step 3, and not before", "Luke's witness rules, parents, unit types and hard places"),
          ("Luke/pmarks_Luke.json", "READ by script if needed, in step 4", "the editions' paragraph marks and where they differ"),
          ("Luke/Luke_rp.txt", "READ by script if needed", "the RP text, verse by verse"), ("Luke/Luke_sbl.txt", "READ by script if needed", "the SBLGNT text"), ("Luke/Luke_web_clean.txt", "READ by script if needed", "the World English Bible"),
          ("Luke/tools/luke_lib.py", "IMPORT if you need it", "loads the three texts"), ("Luke/tools/greek_lib.py", "used by luke_lib", "Greek helpers"),
          ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "READ whole", "the continuation contract the efficiency block names")]
    p = [x for x in p if (SP / x[0]).is_file() or x[0] != "Luke/tools/greek_lib.py"]
    rng = {g: lmc.ledger_range(w.M8, g) for g in ("OW-48", "OW-49")}
    led = "- `SP\\..\\ERROR_PATTERN_LEDGER.v1.md`: READ lines %d-%d and %d-%d only, if you wish to verify the grant. Other sessions append to its end while you read, so it carries no digest here; those lines do not change." % (*rng["OW-48"], *rng["OW-49"])
    return man, mine, p, led


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--lane", required=True, choices=list(JOIN)); ap.add_argument("--execution", type=int, default=1); ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(); model, (lo, hi) = MODEL["F" if a.lane[0] == "F" else "S"], SITTING.get(a.lane[1:], (1, 11)); att = "luke_reader_%s_a1" % a.lane; tag = a.lane + ("" if a.execution == 1 else "_e%d" % a.execution); out = OUTS / ("reader_" + tag)
    man, mine, P, led = pins(a.lane, lo, hi); rows, uses = ["| input | sha256 |", "|---|---|"], ["", "How you may use each input:", ""]
    for rel, use, what in P:
        win = "SP\\" + rel.replace("/", "\\"); rows.append("| `%s` | `%s` |" % (win, w.sha((SP / rel).read_bytes()))); uses.append("- `%s`: %s. %s." % (win, use, what[0].upper() + what[1:]))
    uses.append(led); num = lambda s: [tuple(map(int, x)) for x in re.findall(r"(\d+)[:.](\d+)", s)]  # noqa: E731
    wj = json.loads((WORDS / "words.json").read_text(encoding="utf-8")); need = set(range(lo, hi + 1)) if a.lane != "J" else {4, 5, 8, 9}; need |= {5} if a.lane == "F1" else {9} if a.lane == "F2" else set(); ext = [e for n, e in enumerate(wj["extracts"], 1) if n in need]
    if [num(e["range"]) for e in wj["extracts"]] != [num(k["range"]) for k in man["packets"]]: raise SystemExit("REFUSED: the word extracts do not cover the packets' ranges")
    uses += ["", "The word extracts, outside SP. The lookup checks each digest when it opens the file:", "", "| file in `%s` | sha256 |" % WORDS, "|---|---|", "| `words.json` | `%s` |" % w.sha((WORDS / "words.json").read_bytes())]
    for e in ext:
        if w.sha((WORDS / e["file"]).read_bytes()) != e["sha256"]: raise SystemExit("REFUSED: %s is not at its digest" % e["file"])
        uses.append("| `%s` | `%s` |" % (e["file"], e["sha256"]))
    meth = (w.M8 / "BIBLE_CHUNKING_METHOD.v9.md").read_text(encoding="utf-8").split("\n"); s3, s5 = ([i for i, x in enumerate(meth, 1) if x.startswith(h)] for h in ("## 3. What a chunk is", "## 5. "))
    if len(s3) != 1 or len(s5) != 1: raise SystemExit("REFUSED: the method's §3 or §5 heading is not single")
    ab = ["%s:%s" % tuple(str(x).split(".")[-2:]) for x in luke_lib.load_pmarks()["sbl_absent_verses"]]
    kb = sorted(round(k[q]["bytes"] / 1024) for k in mine for q in ("text", "rows_md")); eff = w.worker_block(w.M8)
    cmd = lambda x: "`python -B SP\\Luke\\review\\assemble_review.v2.py --out %s --reviewer-model %s %s`" % (out, model, x)  # noqa: E731
    jn = JOIN[a.lane]; own = [k for k in mine if k["n"] < 90]; jj = [k for k in mine if k["n"] > 90]; jcmd = jn and cmd("--packets SP\\Luke\\review\\r1\\joins\\packets --packets-range %d-%d" % (jn[0], jn[-1]))
    if a.lane == "J":
        sit = "**This is a short separate reading: packets 91 and 92, Luke %s and %s, 8 rows.** Other readings\ntake the rest." % tuple(k["range"] for k in jj); each, run, wr = "91 and then 92", "Run " + jcmd, "`%s\\join_review.json`" % out
    else:
        sit = "**This sitting is packets %02d to %02d: Luke %s-%s, %d rows%s.** The other sittings\ntake the rest.%s" % (lo, hi, own[0]["range"].split("-")[0], own[-1]["range"].split("-")[1], sum(k["rows"] for k in own), ", and one short extra packet, %d: Luke %s, 4 rows" % (jn[0], jj[0]["range"]) if jn else "",
              " Packet %d overlaps your last packet and runs on into the next sitting's verses. Two of its rows are also in packet %02d: judge them again there, with the wider view, and let the two verdicts differ if they do." % (jn[0], hi) if jn else "")
        each, run, wr = "from %02d to %02d%s" % (lo, hi, ", and then %d" % jn[0] if jn else ""), "Run " + cmd("--packets-range %d-%d" % (lo, hi)) + (", and then " + jcmd if jn else ""), "`%s\\part_review.json`" % out + (", or `join_review.json` for packet %d" % jn[0] if jn else "")
    fill = {"{{SITTING}}": sit, "{{EACH}}": each, "{{RUN}}": run, "{{WRITES}}": wr, "{{MODEL}}": model, "{{N_ROWS}}": str(man["rows"]), "{{MY_ROWS}}": str(sum(k["rows"] for k in mine)), "{{RANGE}}": ", ".join(k["range"] for k in mine),
            "{{FIRST}}": "%02d" % lo, "{{LAST}}": "%02d" % hi, "{{PRANGE}}": "%d-%d" % (lo, hi), "{{KB}}": "%d to %d" % (kb[0], kb[-1]), "{{ATTEMPT}}": att, "{{EXECUTION}}": "%s#e%d" % (att, a.execution),
            "{{EFFICIENCY}}": eff + "EFFICIENCY-OUT: %s\n" % out, "{{OUT}}": str(out), "{{SP}}": str(SP), "{{PINS}}": "\n".join(rows + uses), "{{METHOD_LINES}}": "%d-%d" % (s3[0], s5[0] - 1),
            "{{ABSENT}}": " and ".join(ab), "{{CALLS}}": "40" if a.lane == "J" else "130", "{{WORDS}}": str(WORDS), "{{WORDS_MB}}": str(round(sum(e["bytes"] for e in wj["extracts"]) / 1e6))}
    body = (HERE / "BRIEF_READER.template.v2.md").read_text(encoding="utf-8")
    for k, v in fill.items(): body = body.replace(k, v)
    if "{{" in body or body.count("LANE-MODEL: ") != 1: raise SystemExit("REFUSED: an unfilled placeholder, or not one LANE-MODEL line")
    rep = {"lane": a.lane, "model": model, "range": fill["{{RANGE}}"], "rows": int(fill["{{MY_ROWS}}"]), "packets": len(mine), "pins": len(P), "brief_bytes": len(body.encode("utf-8")), "out": str(out)}
    if a.dry_run: print(json.dumps({"dry_run": True, **rep})); return 0
    brief, msgf = HERE / ("BRIEF_READER_%s.md" % tag), HERE / ("launch_message_READER_%s.txt" % tag)
    w.write_once(brief, body.encode("utf-8")); b = w.sha(brief.read_bytes())
    w.write_once(msgf, w.MESSAGE.format(authority=lmc.authority_paragraph("Luke", w.M8, role="reader", model=model), brief=str(brief), sha=b, work=WORK, efficiency=eff, out=str(out)).encode("utf-8"))
    r = subprocess.run([sys.executable, "-B", "campaign/_launch_message_check.py", "--book", "Luke", "--message", str(msgf), "--lane-model", model], cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"))
    print(json.dumps({**rep, "brief_sha256": b, "message_sha256": w.sha(msgf.read_bytes()), "check": json.loads(r.stdout)}, ensure_ascii=False)); return 0


if __name__ == "__main__":
    sys.exit(main())
