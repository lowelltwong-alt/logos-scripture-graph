"""Was 7:1 (the break 6:15/7:1 both readers drew, which our rows lack) shown to either reader before its own division? Read-only; prints one JSON report.
The parent's order of 2026-12-21: "was 6:15/7:1 or 7:1 at the start or end of a reader file, in an example or anywhere else in the papers either reader saw before its division?"
Papers before the division, per lane (as the briefs pin them): the filled brief up to its step on the rows, the launch message, the method lines the brief names, the
continuation contract, the ledger lines the brief names, what the word lookup prints as its rules, and the sitting's text files. Looked for:
  a place: 7:1 alone, 6:15/7:1, a range that ends at 6:15 or begins at 7:1 (6:8-15, 6:8-6:15, 7:1-8, 7:1-7:53 ...), in any form C:V or C.V;
  in a text file: a file that begins at 7:1 or ends at 6:15, and anything at the head of 7:1 or the end of 6:15 that is not the edition's own words (a mark, a number, a
  capital in the Greek, a repeated opening quotation mark), plus what the three editions themselves have there (RP's paragraph mark, a capital in SBLGNT, a WEB paragraph),
  which the readers did not see in that form, reported so the record can say so.
usage: check_71_shown.py OUT.json"""
import json, os, re, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); R = SP / "Acts/review"; rd = lambda p: Path(p).read_text(encoding="utf-8")  # noqa: E731
PL = re.compile(r"(?<![\d:.])(?:7[:.]1(?![\d])(?:\s*[-–]\s*(?:7[:.])?\d+)?|6[:.]15\s*/\s*7[:.]1(?!\d)|6[:.]\d+\s*[-–]\s*(?:6[:.])?15(?!\d))")
TX = json.loads(rd(R / "r1/texts/texts.json"))["texts"]; out = {"lanes": {}, "places_found": 0}
rules = subprocess.run([sys.executable, "-B", str(R / "word_lookup.py"), r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_rv\words_t", "rules"], capture_output=True, text=True, encoding="utf-8", env=dict(os.environ, PYTHONUTF8="1")).stdout
M = rd(SP.parent / "BIBLE_CHUNKING_METHOD.v9.md").split("\n"); L = rd(SP.parent / "ERROR_PATTERN_LEDGER.v1.md").split("\n"); C = rd(SP / "campaign/REVIEWER_CONTINUATION_CONTRACT.v1.md")
for lane in ("S1", "S2", "S3", "F1", "F2", "F3"):
    b = rd(R / ("BRIEF_READER_%s.md" % lane)); m = rd(R / ("launch_message_READER_%s.txt" % lane))
    cut = re.search(r"(?m)^4\. ", b); pre_b = b[:cut.start()] if cut else b
    ml = re.search(r"CHUNKING_METHOD\.v9\.md`, lines (\d+)-(\d+)|READ lines (\d+)-(\d+) of the method|lines (\d+)-(\d+)", b); g = [int(x) for x in ml.groups() if x][:2]
    ll = re.search(r"LEDGER\.v1\.md`: READ lines (\d+)-(\d+) and (\d+)-(\d+)", b); led = "\n".join(L[int(ll[1]) - 1:int(ll[2])] + L[int(ll[3]) - 1:int(ll[4])])
    papers = {"brief before step 4": pre_b, "brief, whole": b, "launch message": m, "method lines %d-%d" % tuple(g): "\n".join(M[g[0] - 1:g[1]]), "continuation contract": C, "ledger lines": led, "word lookup rules": rules}
    o = out["lanes"][lane] = {"step_4_found_in_brief": bool(cut), "places": {k: [t[max(0, x.start() - 40):x.end() + 30].replace("\n", " ") for x in PL.finditer(t)] for k, t in papers.items()}, "text_files": {}}
    out["places_found"] += sum(len(v) for k, v in o["places"].items() if k != "brief, whole")
    for t in [t for t in TX if t["sitting"] == int(lane[1])]:
        f = rd(R / "r1/texts" / t["file"]); a, z = t["range"].split("-")
        blk = re.search(r"(?ms)^## 6:15\n(.*?)(?=^## )", f); blk7 = re.search(r"(?ms)^## 7:1\n(.*?)(?=^## |\Z)", f)
        o["text_files"][t["file"]] = {"range": t["range"], "begins_at_7:1": a == "7:1", "ends_at_6:15": z == "6:15", "holds_6:15_and_7:1": bool(blk and blk7),
                                      "heading_7:1_bare": bool(re.search(r"(?m)^## 7:1$", f)) if blk7 else None,
                                      "7:1_lines": [l[:90] for l in blk7[1].strip().split("\n")] if blk7 else None, "6:15_lines_end": [l[-60:] for l in blk[1].strip().split("\n")] if blk else None}
# What the editions themselves have at 7:1 (the readers saw the verses, not these marks)
pm = json.loads(rd(SP / "Acts/pmarks_Acts.json")); keys = {k: pm[k] for k in pm if isinstance(pm[k], (dict, list))}
hit = {k: (("Acts.7.1" in v or "7:1" in v) if isinstance(v, (dict, list)) else None) for k, v in keys.items()}
sbl = [l for l in rd(SP / "Acts/Acts_sbl.txt").split("\n") if l.startswith("Acts.7.1\t")]; rp = [l for l in rd(SP / "Acts/Acts_rp.txt").split("\n") if l.startswith("Acts.7.1\t")]
out["editions_at_7:1"] = {"pmarks_keys_holding_7:1": {k: v for k, v in hit.items() if v}, "sblgnt_first_letter_capital": bool(sbl) and sbl[0].split("\t")[1].lstrip("⸀⸂⸃ ")[:1].isupper(), "rp_first_letter_capital": bool(rp) and rp[0].split("\t")[1][:1].isupper()}
Path(sys.argv[1]).write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print(json.dumps({"places_found_before_division": out["places_found"], "by_lane": {l: {k: len(v) for k, v in o["places"].items() if v} for l, o in out["lanes"].items()},
                  "text_files_holding_7:1": {l: [n for n, x in o["text_files"].items() if x["holds_6:15_and_7:1"]] for l, o in out["lanes"].items()},
                  "file_edges_at_7:1": [n for o in out["lanes"].values() for n, x in o["text_files"].items() if x["begins_at_7:1"] or x["ends_at_6:15"]], "editions": out["editions_at_7:1"]}, ensure_ascii=False))
