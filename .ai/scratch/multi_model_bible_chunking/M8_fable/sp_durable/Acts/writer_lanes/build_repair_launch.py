"""Build the repair lane's brief and launch message (R1), on the writer builder's own parts. usage: build_repair_launch.py [--dry-run]"""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
import build_writer_launch as B                                                                          # noqa: E402
from build_launch import MESSAGE, write_once, sha, common, _grant, M8, worker_block                       # noqa: E402
SP, BK = B.SP, B.BK; attempt = "acts_writer_R1_a1"; out = Path(B.SCR) / "lane_R1"
WORK = "rewording listed sentences in the candidate chunk rows of the book, each against its evidence, with deterministic self-checks"
g = _grant("writer"); eff = worker_block(M8)
PACK, ROWS = "Acts/writer/repair_pack.v2.jsonl", "Acts/writer/draft_rows_combined.jsonl"
pack = [json.loads(l) for l in (SP / PACK).read_text(encoding="utf-8").splitlines()]
PINS = [(PACK, "READ whole, FIRST", "the sentences, their faults and the evidence"), (ROWS, "READ by script, only the rows the pack names", "the joined rows"),
        ("Acts/Acts_rp.txt", "READ by verse", "RP"), ("Acts/Acts_sbl.txt", "READ by verse", "SBLGNT, with its signs in the bytes"), ("Acts/Acts_web_clean.txt", "READ by verse", "WEB"),
        ("Acts/p0_scripts/apply_repairs_acts.py", "RUN in place; it writes only the --out file", "the applier"),
        ("Acts/tools/acts_lib.py", "IMPORTED by the tools", "the Acts witness loader"), ("../greek_substrate/tools/greek_lib.py", "IMPORTED by acts_lib; never run", "Greek helpers"),
        ("Acts/tools/run_validator_suite.py", "RUN on a private copy (writes <copy>.validator_report.json)", "the suite")] + [("Acts/tools/" + f, "run only by run_validator_suite.py", "suite member") for f in B.SUITE] + [
        ("Acts/lexical/lexical_layer.py", "RUN in place, its `verse` and `lemma` commands only", "the original-language layer (OW-45)"), ("Acts/lexical/MANIFEST.v1.json", "READ only through the layer", "the layer's digests"),
        ("Acts/lexical/acts_words.v1.jsonl", "READ only through the layer and the checkers", "the layer's words"), ("Acts/lexical/acts_lemmas.v1.jsonl", "READ only through the layer and the checkers", "the layer's lemmas")] + B.PINS_RUNNER
def build(dry):
    grant, rng, authority = g
    pins = PINS + common(grant, rng); rows, uses = ["| File | sha256 |", "|---|---|"], ["", "How each pinned file is used:", ""]
    for rel, use, why in pins:
        b = (SP / rel).read_bytes()
        if b"\r" in b: raise SystemExit("REFUSED: %s holds CR bytes" % rel)
        rows.append("| `SP\\%s` | `%s` |" % (rel.replace("/", "\\"), sha(b))); uses.append("- `SP\\%s`: %s; %s." % (rel.replace("/", "\\"), use, why))
    body = (HERE / "BRIEF_R1.template.md").read_text(encoding="utf-8")
    for k, v in {"{{ATTEMPT}}": attempt, "{{EXECUTION}}": attempt + "#e1", "{{EFFICIENCY}}": eff, "{{OUT}}": str(out), "{{SPF}}": str(SP).replace("\\", "/"), "{{SP}}": str(SP), "{{PINS}}": "\n".join(rows + uses),
                 "{{COUNT}}": str(len(pack)), "{{FAULTS}}": str(sum(len(e["faults"]) for e in pack)), "{{ROWS}}": str(len({e["row"] for e in pack}))}.items():
        if k not in body: raise SystemExit("REFUSED: the template has no %s" % k)
        body = body.replace(k, v)
    if "{{" in body: raise SystemExit("REFUSED: unfilled placeholders")
    m = B.OTHER_BOOK.search(body)
    if m: raise SystemExit("REFUSED: the brief names another book, %r (E-65)" % m.group(0))
    data = body.encode("utf-8"); brief, mfile = HERE / "BRIEF_R1.md", HERE / "launch_message_R1.txt"
    msg = MESSAGE.format(work=WORK, authority=authority, brief=str(brief), sha=sha(data), efficiency=eff, out=str(out))
    res = {"brief_sha256": sha(data), "brief_lines": body.count("\n"), "pins": len(pins), "message_sha256": sha(msg.encode("utf-8"))}
    if dry: return res
    v = B.run("campaign/_inflight_pin_guard.py", "--book", "Acts", "--target", "Acts/writer_lanes/BRIEF_R1.md")
    if v.get("verdict") != "CLEAR": raise SystemExit("REFUSED: pin guard %s" % json.dumps(v)[:300])
    write_once(brief, data); write_once(mfile, msg.encode("utf-8"))
    res["pin_check"] = B.run("campaign/_brief_pin_check.py", "--brief", str(brief)).get("verdict"); res["launch_check"] = B.run("campaign/_launch_message_check.py", "--book", "Acts", "--message", str(mfile)).get("verdict")
    return res
r = build("--dry-run" in sys.argv); print(json.dumps(r)); sys.exit(0 if "--dry-run" in sys.argv or (r["pin_check"], r["launch_check"]) == ("MATCH", "MATCH") else 1)
