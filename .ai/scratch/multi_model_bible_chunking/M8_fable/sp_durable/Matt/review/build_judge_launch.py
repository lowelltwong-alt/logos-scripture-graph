"""Builds the judge's brief from its template with digests taken from the files, and, only when asked, its launch message. The campaign's launch check has no role `judge`, so the
message carries the lane sentence of role `confirm`, as Mark's judge did, on the coordinating session's order of 2026-12-21, and says in the next sentence that this run is the judge and not the confirm pass. The owner's
words are read from owner_inputs/owner_words_2026-12-21.md; without that file no message is built.
usage: build_judge_launch.py --dry-run | --brief | --message   (run in SP/Matt/review)"""
import argparse, json, os, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); HERE = Path(__file__).resolve().parent; BK = HERE.parent; SP = BK.parent
sys.path[:0] = [str(HERE), str(BK / "writer_lanes"), str(SP / "campaign"), str(BK / "tools")]
import build_writer_launch as w  # noqa: E402
import _launch_message_check as lmc  # noqa: E402
MODEL, ATT = lmc.FABLE, "matt_judge_a1"; OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\114047245999\scratchpad\matt_rv\judge"); WORDS = OUT.parent / "words"; J = "Matt/review/judge/"
WORK = "deciding, between argued divisions of several passages of the book, which one the Greek and English text supports best"
def main():
    ap = argparse.ArgumentParser(); g = ap.add_mutually_exclusive_group(required=True); [g.add_argument(x, action="store_true") for x in ("--dry-run", "--brief", "--message")]; a = ap.parse_args()
    man = json.loads((SP / J / "files.json").read_text(encoding="utf-8"))
    for f in ("J1_text.md", "J2_arguments.md", "J3_rows.md"):
        if w.sha((SP / J / f).read_bytes()) != man[f]["sha256"]: raise SystemExit("REFUSED: %s is not at its digest" % f)
    P = [(J + "J1_text.md", "READ whole in step 1", "The passages: verses only"), (J + "J2_arguments.md", "READ whole in step 2, and not before FIRST.json has passed", "The arguments"), (J + "J3_rows.md", "READ whole in step 3, and not before DRAFT.json has passed", "The rows as they stand"),
         (J + "judge_check.py", "RUN as named in each step; do not open it", "The checker"), (J + "files.json", "for judge_check.py; never open it", "For the checker"), ("Matt/review/word_lookup.py", "RUN as named above", "The word lookup over the extracts listed after this table"),
         ("../BIBLE_CHUNKING_METHOD.v9.md", "READ the named lines only", "What a unit is, and what licenses a boundary"), ("Matt/Matt_rp.txt", "READ by script if needed, from step 1 on", "The RP text, verse by verse"), ("Matt/Matt_sbl.txt", "READ by script if needed", "The SBLGNT text"), ("Matt/Matt_web_clean.txt", "READ by script if needed", "The World English Bible"),
         ("Matt/tools/matt_lib.py", "IMPORT if you need it", "Loads the three texts"), ("../greek_substrate/tools/greek_lib.py", "used by matt_lib; do not open", "Greek helpers"), ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "READ whole", "The continuation contract the efficiency block names")]
    rows, uses = ["| input | sha256 |", "|---|---|"], ["", "How you may use each input:", ""]
    for rel, use, what in P: win = "SP\\" + rel.replace("/", "\\"); rows.append("| `%s` | `%s` |" % (win, w.sha((SP / rel).read_bytes()))); uses.append("- `%s`: %s. %s." % (win, use, what))
    wj = json.loads((WORDS / "words.json").read_text(encoding="utf-8")); uses += ["", "The word extract, outside SP. The lookup checks its digest when it opens the file:", "", "| file in `%s` | sha256 |" % WORDS, "|---|---|", "| `words.json` | `%s` |" % w.sha((WORDS / "words.json").read_bytes())]
    for e in wj["extracts"]:
        if w.sha((WORDS / e["file"]).read_bytes()) != e["sha256"]: raise SystemExit("REFUSED: %s is not at its digest" % e["file"])
        uses.append("| `%s` | `%s` |" % (e["file"], e["sha256"]))
    meth = (w.M8 / "BIBLE_CHUNKING_METHOD.v9.md").read_text(encoding="utf-8").split("\n"); s3, s5 = ([i for i, x in enumerate(meth, 1) if x.startswith(h)] for h in ("## 3. What a chunk is", "## 5. "))
    if len(s3) != 1 or len(s5) != 1: raise SystemExit("REFUSED: the method's §3 or §5 heading is not single")
    eff = w.worker_block(w.M8); body = (HERE / "BRIEF_JUDGE.template.md").read_text(encoding="utf-8")
    for k, v in {"{{MODEL}}": MODEL, "{{ATTEMPT}}": ATT, "{{EXECUTION}}": ATT + "#e1", "{{EFFICIENCY}}": eff + "EFFICIENCY-OUT: %s\n" % OUT, "{{OUT}}": str(OUT), "{{SP}}": str(SP), "{{WORDS}}": str(WORDS), "{{PINS}}": "\n".join(rows + uses), "{{METHOD_LINES}}": "%d-%d" % (s3[0], s5[0] - 1), "{{CALLS}}": "90"}.items(): body = body.replace(k, v)
    if "{{" in body or body.count("LANE-MODEL: ") != 1: raise SystemExit("REFUSED: an unfilled placeholder, or not one LANE-MODEL line")
    rep = {"model": MODEL, "pins": len(P), "brief_bytes": len(body.encode("utf-8"))}; brief = HERE / "BRIEF_JUDGE.md"
    if a.dry_run: print(json.dumps({"dry_run": True, **rep})); return 0
    if a.brief: w.write_once(brief, body.encode("utf-8")); print(json.dumps({**rep, "brief_sha256": w.sha(brief.read_bytes())})); return 0
    own = (BK / "owner_inputs/owner_words_2026-12-21.md").read_text(encoding="utf-8")
    if "> yes I approve all four" not in own: raise SystemExit("REFUSED: the owner's words are not on file")
    lane = lmc.lane_sentence("Matt", "confirm", MODEL) + " This run is the judge between the two readers, not the confirm pass. Lowell approved it: \"yes I approve all four\", typed in the coordinating session's chat (local_f077ec81-ff5c-48f2-8473-8241f49e34e1) at 2026-12-21T15:26:58Z, in answer to four questions, the first of which was this one. The question and the answer are filed with Matthew's owner inputs; you do not open that file."
    if brief.read_bytes() != body.encode("utf-8"): raise SystemExit("REFUSED: an input changed after the brief was built")
    msgf = HERE / "launch_message_JUDGE.txt"; w.write_once(msgf, w.MESSAGE.format(ledger=str(w.LEDGER), lane=lane, brief=str(brief), sha=w.sha(brief.read_bytes()), work=WORK, efficiency=eff, out=str(OUT)).encode("utf-8"))
    r = subprocess.run([sys.executable, "-B", "campaign/_launch_message_check.py", "--book", "Matt", "--message", str(msgf), "--lane-model", MODEL], cwd=str(SP), capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"))
    print(json.dumps({**rep, "message_sha256": w.sha(msgf.read_bytes()), "check": json.loads(r.stdout)}, ensure_ascii=False)); return 0
if __name__ == "__main__": sys.exit(main())
