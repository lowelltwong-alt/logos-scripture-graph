"""Build the brief and launch message of one sitting of one blind full-read reader of Acts (OW-49). Ported from Mark's builder.
Two readers (S = Sonnet, F = Fable), three sittings each; one template and the same packets for both, so a sitting's two briefs differ
only in the model, the attempt id and the OUT path.
Writes, create-only: Acts/review/BRIEF_READER_<lane>.md and launch_message_READER_<lane>.txt. --dry-run writes nothing.
The message form, the efficiency block and write_once come from writer_lanes/build_writer_launch.py; the authority paragraph from the
shared launch check, with role reader.
Both readers take the join packets from the start: 91 in sitting 1, 92 in sitting 2. No lane reads the joins alone.
usage: build_reader_launch.py --lane S1|S2|S3|F1|F2|F3 [--execution N] [--dry-run]"""
import argparse, json, os, re, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent; BK = HERE.parent; SP = BK.parent
sys.path[:0] = [str(BK / "writer_lanes"), str(SP / "campaign"), str(BK / "tools")]
import build_writer_launch as w  # noqa: E402
import _launch_message_check as lmc  # noqa: E402
MODEL = {"F": lmc.FABLE, "S": lmc.SONNET}; SITTING = {"1": (1, 4), "2": (5, 8), "3": (9, 12)}; JOIN = {k + n: v for k in "SF" for n, v in (("1", [91]), ("2", [92]), ("3", []))}
OUTS = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_rv"); WORDS = OUTS / "words_t"
WORK = "reading candidate rows of the book against the Greek and English text and recording a keep or change verdict for each"
ROUND = "r1"


def pins(lane, lo, hi):
    man = json.loads((HERE / ROUND / "packets" / "packets.json").read_text(encoding="utf-8")); mine = [k for k in man["packets"] if lo <= k["n"] <= hi]; p = []
    jm = json.loads((HERE / ROUND / "joins/packets/packets.json").read_text(encoding="utf-8")); mine += [dict(k, dir="joins/packets") for k in jm["packets"] if k["n"] in JOIN[lane]]
    if jm["taken_from_sha256"] != man["rows_file_sha256"]: raise SystemExit("REFUSED: the join packets were built from other rows")
    # What stands in the brief before step 2 names no count of rows and no range of a packet: both show our own edges (the parent's order, 2026-12-21).
    tx = [t for t in json.loads((HERE / ROUND / "texts" / "texts.json").read_text(encoding="utf-8"))["texts"] if t["sitting"] == int(lane[1:])]
    for f, d, use, what in [("Acts/review/%s/texts/%s" % (ROUND, t["file"]), t["sha256"], "READ whole in step 2", "Acts %s" % t["range"]) for t in tx] + [("Acts/review/%s/%s/%s" % (ROUND, k.get("dir", "packets"), k["rows_md"]["file"]), k["rows_md"]["sha256"], "READ whole in step 4, and not before", "the rows of one packet") for k in mine]:
        if w.sha((SP / f).read_bytes()) != d: raise SystemExit("REFUSED: %s is not at its digest" % f)
        p.append((f, use, what))
    if w.sha((HERE / ROUND / "reviewed_rows.jsonl").read_bytes()) != man["rows_file_sha256"]: raise SystemExit("REFUSED: the packets were built from other rows")
    base = "Acts/review/%s/" % ROUND
    if JOIN[lane]: p += [(base + "joins/packets/packets.json", "for assemble_review.v2.py; never open it", "the list of the packets numbered 91 and 92"), (base + "joins/reviewed_rows.jsonl", "for assemble_review.v2.py; never open it", "the rows of packets 91 and 92, as data")]
    p += [(base + "packets/packets.json", "for assemble_review.py; never open it", "the packet list"), (base + "texts/texts.json", "for close_division.py; never open it", "the list of the text files"), (base + "reviewed_rows.jsonl", "for assemble_review.py; never open it: the rows files show every row of your sitting", "the rows under review, as data"),
          ("Acts/writer_lanes/run_py.sh", "RUN", "the one way to start a script; it refuses everything else"),
          ("Acts/review/word_lookup.py", "RUN as named above", "the word lookup over the extracts listed after this table"),
          ("Acts/review/close_division.py", "RUN once at the end of step 2", "the tool that closes your own division"),
          ("Acts/review/assemble_review.v2.py", "RUN as named below", "the checker that writes your review file"),
          ("../BIBLE_CHUNKING_METHOD.v9.md", "READ the named lines only", "what a chunk is, and what licenses a boundary"),
          ("Acts/book_strategy_Acts.md", "READ §3 and §5 to §7 in step 3, and not before", "Acts's witness rules, parents, unit types and hard places"),
          ("Acts/pmarks_Acts.json", "READ by script if needed, in step 4", "the editions' paragraph marks and where they differ"),
          ("Acts/Acts_rp.txt", "READ by script if needed, in step 4", "the RP text, verse by verse"), ("Acts/Acts_sbl.txt", "READ by script if needed, in step 4", "the SBLGNT text"), ("Acts/Acts_web_clean.txt", "READ by script if needed, in step 4", "the World English Bible"),
          ("Acts/tools/acts_lib.py", "IMPORT if you need it", "loads the three texts"), ("Acts/tools/greek_lib.py", "used by acts_lib", "Greek helpers"),
          ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "READ whole", "the continuation contract the efficiency block names")]
    p = [x for x in p if (SP / x[0]).is_file() or x[0] != "Acts/tools/greek_lib.py"]
    rng = {g: lmc.ledger_range(w.M8, g) for g in ("OW-48", "OW-49")}
    led = "- `SP\\..\\ERROR_PATTERN_LEDGER.v1.md`: READ lines %d-%d and %d-%d only, if you wish to verify the grant. Other sessions append to its end while you read, so it carries no digest here; those lines do not change." % (*rng["OW-48"], *rng["OW-49"])
    return man, mine, p, led, tx


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--lane", required=True, choices=list(JOIN)); ap.add_argument("--execution", type=int, default=1); ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(); model, (lo, hi) = MODEL["F" if a.lane[0] == "F" else "S"], SITTING[a.lane[1:]]; att = "acts_reader_%s_a1" % a.lane; tag = a.lane + ("" if a.execution == 1 else "_e%d" % a.execution); out = OUTS / ("reader_" + tag)
    man, mine, P, led, tx = pins(a.lane, lo, hi); rows, uses = ["| input | sha256 |", "|---|---|"], ["", "How you may use each input:", ""]
    for rel, use, what in P:
        win = "SP\\" + rel.replace("/", "\\"); rows.append("| `%s` | `%s` |" % (win, w.sha((SP / rel).read_bytes()))); uses.append("- `%s`: %s. %s." % (win, use, what[0].upper() + what[1:]))
    uses.append(led); num = lambda s: [tuple(map(int, x)) for x in re.findall(r"(\d+)[:.](\d+)", s)]  # noqa: E731
    wj = json.loads((WORDS / "words.json").read_text(encoding="utf-8")); ALLT = json.loads((HERE / ROUND / "texts" / "texts.json").read_text(encoding="utf-8"))["texts"]; need = {t["n"] for t in tx}; ext = [e for n, e in enumerate(wj["extracts"], 1) if n in need]
    if [num(e["range"]) for e in wj["extracts"]] != [num(t["range"]) for t in ALLT]: raise SystemExit("REFUSED: the word extracts do not cover the text files' ranges")
    uses += ["", "The word extracts, outside SP. The lookup checks each digest when it opens the file:", "", "| file in `%s` | sha256 |" % WORDS, "|---|---|", "| `words.json` | `%s` |" % w.sha((WORDS / "words.json").read_bytes())]
    for e in ext:
        if w.sha((WORDS / e["file"]).read_bytes()) != e["sha256"]: raise SystemExit("REFUSED: %s is not at its digest" % e["file"])
        uses.append("| `%s` | `%s` |" % (e["file"], e["sha256"]))
    meth = (w.M8 / "BIBLE_CHUNKING_METHOD.v9.md").read_text(encoding="utf-8").split("\n"); s3, s5 = ([i for i, x in enumerate(meth, 1) if x.startswith(h)] for h in ("## 3. What a chunk is", "## 5. "))
    if len(s3) != 1 or len(s5) != 1: raise SystemExit("REFUSED: the method's §3 or §5 heading is not single")
    kb = sorted([round(t["bytes"] / 1024) for t in tx] + [round(k["rows_md"]["bytes"] / 1024) for k in mine]); eff = w.worker_block(w.M8)
    cmd = lambda x: "`run_py.sh %s/Acts/review/assemble_review.v2.py --out %s --reviewer-model %s %s`" % (str(SP).replace("\\", "/"), str(out).replace("\\", "/"), model, x)  # noqa: E731
    jn = JOIN[a.lane]; jcmd = jn and cmd("--packets %s/Acts/review/r1/joins/packets --packets-range %d-%d" % (str(SP).replace("\\", "/"), jn[0], jn[-1]))
    if True:
        sit = "**This sitting is the text files T%02d to T%02d: Acts %s-%s.** The other sittings take the\nrest, and neighbouring sittings overlap." % (tx[0]["n"], tx[-1]["n"], tx[0]["range"].split("-")[0], tx[-1]["range"].split("-")[1])
        each, run, wr = "from %02d to %02d%s" % (lo, hi, ", and then %d" % jn[0] if jn else ""), "Run " + cmd("--packets-range %d-%d" % (lo, hi)) + (", and then " + jcmd if jn else ""), "`%s\\part_review.json`" % out + (", or `join_review.json` for packet %d" % jn[0] if jn else "")
    fill = {"{{SITTING}}": sit, "{{EACH}}": each, "{{RUN}}": run, "{{WRITES}}": wr, "{{MODEL}}": model, "{{TEXTS}}": "T%02d to T%02d" % (tx[0]["n"], tx[-1]["n"]), "{{CLOSE}}": "`run_py.sh %s/Acts/review/close_division.py --sitting %s --out %s`" % (str(SP).replace("\\", "/"), a.lane[1:], str(out).replace("\\", "/")),
            "{{FIRST}}": "%02d" % lo, "{{LAST}}": "%02d" % hi, "{{PRANGE}}": "%d-%d" % (lo, hi), "{{KB}}": "%d to %d" % (kb[0], kb[-1]), "{{ATTEMPT}}": att, "{{EXECUTION}}": "%s#e%d" % (att, a.execution),
            "{{EFFICIENCY}}": eff + "EFFICIENCY-OUT: %s\n" % out, "{{OUT}}": str(out), "{{SPF}}": str(SP).replace("\\", "/"), "{{SP}}": str(SP), "{{PINS}}": "\n".join(rows + uses), "{{METHOD_LINES}}": "%d-%d" % (s3[0], s5[0] - 1),
            "{{CALLS}}": "130", "{{WORDS}}": str(WORDS), "{{WORDS_MB}}": str(round(sum(e["bytes"] for e in wj["extracts"]) / 1e6))}
    body = (HERE / "BRIEF_READER.template.md").read_text(encoding="utf-8")
    for k, v in fill.items(): body = body.replace(k, v)
    if "{{" in body or body.count("LANE-MODEL: ") != 1: raise SystemExit("REFUSED: an unfilled placeholder, or not one LANE-MODEL line")
    rep = {"lane": a.lane, "model": model, "texts": fill["{{TEXTS}}"], "rows": sum(k["rows"] for k in mine), "packets": len(mine), "pins": len(P), "brief_bytes": len(body.encode("utf-8")), "out": str(out)}
    if a.dry_run: print(json.dumps({"dry_run": True, **rep})); return 0
    brief, msgf = HERE / ("BRIEF_READER_%s.md" % tag), HERE / ("launch_message_READER_%s.txt" % tag)
    w.write_once(brief, body.encode("utf-8")); b = w.sha(brief.read_bytes())
    w.write_once(msgf, w.MESSAGE.format(authority=lmc.authority_paragraph("Acts", w.M8, role="reader", model=model), brief=str(brief), sha=b, work=WORK, efficiency=eff, out=str(out)).encode("utf-8"))
    r = subprocess.run([sys.executable, "-B", "campaign/_launch_message_check.py", "--book", "Acts", "--message", str(msgf), "--lane-model", model], cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"))
    print(json.dumps({**rep, "brief_sha256": b, "message_sha256": w.sha(msgf.read_bytes()), "check": json.loads(r.stdout)}, ensure_ascii=False)); return 0


if __name__ == "__main__":
    sys.exit(main())
