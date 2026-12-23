"""Build the brief and launch message of one record-check reader of Mark (the fresh Sonnet reader of the decision-trail rule, role record_check), or of the find test (--find INDEX).
Writes, create-only: Mark/review/BRIEF_RECORD_<K>.md and launch_message_RECORD_<K>.txt (or ..._FIND_<F1>); --dry-run writes nothing. Run it through guarded_run.py with the two files as targets.
usage: build_record_launch.py --reader K1 --packet REL --final REL [--execution N] [--calls N] [--dry-run]
       build_record_launch.py --find REL_INDEX --reader F1 --final REL --disputes REL [--execution N] [--dry-run]"""
import argparse, importlib.util, json, re, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent; BK = HERE.parent; SP = BK.parent; sys.path[:0] = [str(HERE), str(BK / "tools")]
import build_fix_confirm_launch as bf  # noqa: E402
spec = importlib.util.spec_from_file_location("lcl", BK / "p0_scripts/launch_check_lean.py"); lcl = importlib.util.module_from_spec(spec); spec.loader.exec_module(lcl); lmc = lcl.load(); rd, w, win = bf.rd, bf.w, bf.win; MODEL = lcl.MODEL
WORK = {"RECORD": "checking the saved record of why each candidate passage of the book was divided as it was", "FIND": "trying as a newcomer to find out from the index alone why the hardest division of the book was made"}


CORRECTED = """**Your share, and what is different this time.** Two readers, K1 and K2, read this record before you. Both gave it "fail", with findings numbered K1-.. and K2-... It was then corrected, and only the entries that changed are
here. They are shared by %d fresh readers. You are %s, with parts %02d to %02d: %d hard decisions. Do not open any other part.
- Under each story stands **"What was changed since the first two readers read it"**: the old wording, the finding, and what was done. The entry and the story above it are the new ones. Mark the new ones **whole**, not only the changed sentence: a correction can
  bring in a new fault, and the first readers can have missed one.
- For each change ask three things. Is the new wording true? Does it meet the finding? Was the finding itself right? A reader can be wrong, and a true sentence may have been spoiled.
- **The rule on open doubts**, which many changes follow: "Still open" names a place when the confidence is held down for it or a question about it was sent on. If a reader first called an edge unsure and later kept it, the entry or its story says who, and that they kept
  it after reading the reasons. "Nothing was left open" stands only where neither applies. Hold every entry to it.
- `Q_sources.md` holds what the first two readers' packets lacked: which parts of the text the full readers were given one after the other, the confirm readers' own first lists with their reasons, and what the writers themselves reported as uncertain. Where an entry says
  "the writer's own report", look there. The WEB text in the reasons files was missing for the first two readers as well, so any statement about it has not been checked by a reader yet.
- `text` and `old` are quoted from the new entry or story, never from the old wording. `where` may also be `before_after` (the lists of Greek word numbers) or `positions` (the first marks as the entry gives them).

"""
OTHERS_STEP = """
**After the last part.** Read `Q_others.md` whole. It shows three corrections that belong to no single entry: the note on the first marks, one Greek word, and the opening of the page a visitor reads. Is each new wording true, and does it meet the finding? Check the counts
against `Q_marks.md` and `Q_sources.md`. What you cannot check goes into `not_checked`.
"""
OTHERS_FILE = """
And one more, `{{OUT}}\\L.json`:

```
{"reviewer_model": "{{MODEL}}", "others": [{"n": 1, "verdict": "true", "why": "<what shows it; for false, the exact words that are wrong and what should stand>"}]}
```
"""


def main():
    ap = argparse.ArgumentParser(); [ap.add_argument("--" + k) for k in ("reader", "packet", "final", "find", "disputes")]; ap.add_argument("--execution", type=int, default=1); ap.add_argument("--calls", type=int); ap.add_argument("--dry-run", action="store_true"); a = ap.parse_args()
    kind = "FIND" if a.find else "RECORD"; K = a.reader; att = "mark_%s_%s_a1" % (kind.lower(), K); tag = "_%s" % K + ("" if a.execution == 1 else "_e%d" % a.execution); out = rd.OUTS / (kind.lower() + tag); digest = lambda r: w.sha((SP / r).read_bytes())  # noqa: E731
    if not re.fullmatch(r"[KF]\d", K or "") or not a.final: raise SystemExit("REFUSED: --reader K<n> or F<n>, and --final")
    n_rows = len([x for x in (SP / a.final).read_text(encoding="utf-8").split("\n") if x]); con = ("campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md", "READ whole", "the continuation contract the efficiency block names"); words = kind == "RECORD"
    if kind == "FIND":
        P = [(a.find, "READ through the tool", "the index entries of Mark, one JSON object per line"), ("campaign/decision_index/show_decision.py", "RUN in place", "prints entries of the index"), con]
        fill = {"{{INDEX}}": win(a.find), "{{INDEX_SHA}}": digest(a.find), "{{ROWS_SHA}}": digest(a.final), "{{DISPUTES_SHA}}": digest(a.disputes)}
    else:
        todo = a.packet + "/todo_%s.json" % K; T = json.loads((SP / todo).read_text(encoding="utf-8")); p1, p2 = T["parts"][0]["part"], T["parts"][-1]["part"]
        if T["rows_sha256"] != digest(a.final): raise SystemExit("REFUSED: the packet was not made from %s" % a.final)
        for f, h in T["files"].items():
            if digest(a.packet + "/" + f) != h: raise SystemExit("REFUSED: %s is not at its packet digest" % f)
        use = {"Q_marks.md": ("READ whole, before part %02d" % p1, "every first mark in the book"), "Q_sources.md": ("READ whole, after Q_marks.md", "the packet list, the confirm readers' own first lists, and what the writers reported as uncertain"), "Q_others.md": ("READ whole, after part %02d" % p2, "three corrections that belong to no single entry"), "Q_last.md": ("READ whole, after part %02d" % p2, "the passages not listed, the Greek words and the opening of the page")}
        P = [(a.packet + "/" + f, *(use.get(f) or ("READ whole, part %d, %s" % (int(f[1:3]), "first" if "reasons" in f else "second"), "the verses and the reasons" if "reasons" in f else "the records, the entries and the stories"))) for f in T["files"]]
        P += [(todo, "for assemble_record_check.py", "the passages to answer"), ("Mark/review/assemble_record_check.py", "RUN as named under FINISH", "the checker that writes your report"), ("Mark/book_strategy_Mark.md", "READ §3 and §5 to §7", "the plan's rules"), ("Mark/review/word_lookup.py", "RUN as named below", "the word lookup over the extracts listed after this table"), con]
        P += [x for x in w.PINS if re.fullmatch(r"Mark/(Mark_(rp|sbl|web_clean)\.txt|tools/(mark_lib|greek_lib)\.py)|\.\./greek_substrate/tools/greek_lib\.py", x[0])]
        n_dec = sum(len(p["ids"]) - len(p["no_entry"]) for p in T["parts"])
        share = "**Your share.** The record is read by %d fresh readers. You are %s, with parts %02d to %02d: %d hard decisions%s. Do not open any other part.\n\n" % (T["readers"], K, p1, p2, n_dec, " and %d others" % len(T["sample"]) if T["sample"] else "")
        if T.get("corrected"): share = CORRECTED % (T["readers"] - 2, K, p1, p2, n_dec)
        if T.get("others"): share += "After the last part comes `Q_others.md`, with one file more to write, `L.json`.\n\n"
        last_step = OTHERS_STEP if T.get("others") else "" if not T["last_part"] else """
**After the last part: the list, the words and the page.** Read `Q_last.md` whole.
1. Its first section shows the %d passages that are not on the list of hard decisions, with the rule. Does any of them meet the rule? It goes into `missing_from_list`.
2. Its second section shows %d words that RP and SBLGNT parse differently, each with an answer on whether the boundary rests on it. Look at the verse. Is the answer right, and is its reason true of this passage?
3. Its third section is the opening of the page that a visitor reads first. Check its counts and statements against `Q_marks.md` and the records you have read. What is wrong goes into `page_faults`. The counts over all the listed passages also cover the other reader's parts: say in `not_checked` what you could not check.
""" % (len(T["not_listed"]), T["words"])
        last_file = OTHERS_FILE if T.get("others") else "" if not T["last_part"] else """
And one more, `{{OUT}}\\L.json`:

```
{"reviewer_model": "{{MODEL}}", "words": [{"n": 1, "verdict": "true", "why": "<what shows it; for false, which part is wrong and what should stand>"}],
 "missing_from_list": [{"decision_id": "...", "why": "<which part of the rule it meets>", "record": "<whose words>"}],
 "page_faults": [{"text": "<exact words>", "why": "<what the record says>", "fix": "..."}]}
```
"""
        fill = {"{{SHARE}}": share, "{{LAST_STEP}}": last_step, "{{LAST_FILE}}": last_file, "{{N_PARTS}}": str(len(T["parts"])), "{{FIRST}}": "%02d" % p1, "{{FIRST_N}}": str(p1), "{{LAST}}": "%02d" % p2, "{{SAMPLE}}": ", ".join("`%s`" % k for k in T["sample"]) or "none in your parts", "{{TODO}}": str(SP / todo), "{{PACKET}}": str(SP / a.packet), "{{CALLS}}": str(a.calls or 60 + 2 * len(T["ids"]))}
    rows_, uses, seen = ["| input | sha256 |", "|---|---|"], ["", "How you may use each input:", ""], set()
    for rel, us, what in P:
        if rel in seen: continue
        seen.add(rel); rows_.append("| `%s` | `%s` |" % (win(rel), digest(rel))); uses.append("- `%s`: %s. %s." % (win(rel), us.rstrip("."), what[0].upper() + what[1:]))
    rng = [lmc.ledger_range(w.M8, g) for g in ("OW-48", "OW-49")]; uses.append("- `SP\\..\\ERROR_PATTERN_LEDGER.v1.md`: READ lines %d-%d and %d-%d only, if you wish to verify the grant. Other sessions append to its end while you work, so it carries no digest here; those lines do not change." % (*rng[0], *rng[1]))
    if words:
        wj = json.loads((rd.WORDS / "words.json").read_text(encoding="utf-8")); uses += ["", "The word extracts, outside SP. The lookup checks each digest when it opens the file:", "", "| file in `%s` | sha256 |" % rd.WORDS, "|---|---|", "| `words.json` | `%s` |" % w.sha((rd.WORDS / "words.json").read_bytes())]
        for e in wj["extracts"]:
            if w.sha((rd.WORDS / e["file"]).read_bytes()) != e["sha256"]: raise SystemExit("REFUSED: %s is not at its digest" % e["file"])
            uses.append("| `%s` | `%s` |" % (e["file"], e["sha256"]))
    eff = w.worker_block(w.M8); body = (HERE / ("BRIEF_%s.template.md" % kind)).read_text(encoding="utf-8")
    fill.update({"{{N_ROWS}}": str(n_rows), "{{LANE}}": K, "{{MODEL}}": MODEL, "{{ATTEMPT}}": att, "{{EXECUTION}}": "%s#e%d" % (att, a.execution), "{{EFFICIENCY}}": eff + "EFFICIENCY-OUT: %s\n" % out, "{{OUT}}": str(out), "{{SP}}": str(SP), "{{WORDS}}": str(rd.WORDS), "{{PINS}}": "\n".join(rows_ + uses)})
    for _ in range(2):
        for k, v in fill.items(): body = body.replace(k, v)
    if re.search(r"\{\{[A-Z_]+\}\}", body) or body.count("LANE-MODEL: ") != 1: raise SystemExit("REFUSED: an unfilled placeholder, or not one LANE-MODEL line")
    auth = lmc.authority_paragraph("Mark", w.M8, role=lcl.ROLE, model=MODEL); rep = {"kind": kind, "model": MODEL, "pins": len(seen), "brief_bytes": len(body.encode("utf-8")), "out": str(out)}
    if a.dry_run: print(json.dumps({"dry_run": True, **rep, "authority": auth})); print(body) if kind == "FIND" else None; return 0
    brief, msgf = HERE / ("BRIEF_%s%s.md" % (kind, tag)), HERE / ("launch_message_%s%s.txt" % (kind, tag)); w.write_once(brief, body.encode("utf-8")); b = w.sha(brief.read_bytes())
    w.write_once(msgf, w.MESSAGE.format(authority=auth, brief=str(brief), sha=b, work=WORK[kind], efficiency=eff, out=str(out)).encode("utf-8"))
    r = subprocess.run([sys.executable, "-B", "Mark/p0_scripts/launch_check_lean.py", "--book", "Mark", "--message", str(msgf), "--lane-model", MODEL], cwd=str(SP), capture_output=True, text=True, encoding="utf-8")
    print(json.dumps({**rep, "brief_sha256": b, "message_sha256": w.sha(msgf.read_bytes()), "check": json.loads(r.stdout)}, ensure_ascii=False)); return 0


if __name__ == "__main__":
    sys.exit(main())
