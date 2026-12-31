"""Build one fix lane's brief and launch message (Acts, the one fix pass), on the writer builder's own parts, as build_repair_launch.py does.
usage: build_fix_launch.py --lane FX1|FX2|FX3 [--execution N --addendum FILE] [--dry-run]   (lives in Acts/fix_pass/tools; the brief and message are written there, create-only)
v2 (2026-12-22): --execution N > 1 builds a re-run of the same attempt (BRIEF_<lane>_eN.md, launch_message_<lane>_eN.txt, OUT lane_<lane>_eN), as append_launch_row.py names them;
--addendum FILE (required exactly when N > 1) is appended to the lane's task section byte for byte."""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent; WL = HERE.parents[1] / "writer_lanes"; sys.path.insert(0, str(WL)); sys.dont_write_bytecode = True
import build_writer_launch as B                                                                          # noqa: E402
from build_launch import MESSAGE, write_once, sha, common, _grant, M8, worker_block                       # noqa: E402
lane = sys.argv[sys.argv.index("--lane") + 1]; assert lane in ("FX1", "FX2", "FX3"), lane
EX = int(sys.argv[sys.argv.index("--execution") + 1]) if "--execution" in sys.argv else 1; TAG = "" if EX == 1 else "_e%d" % EX
ADD = Path(sys.argv[sys.argv.index("--addendum") + 1]).read_text(encoding="utf-8") if "--addendum" in sys.argv else None
if (EX > 1) != (ADD is not None): raise SystemExit("REFUSED: --addendum is required exactly when --execution > 1")
SP = B.SP; attempt = "acts_fix_%s_a1" % lane; out = Path(B.SCR) / ("lane_%s%s" % (lane, TAG)); BUDGET = {"FX1": "70", "FX2": "80", "FX3": "70"}[lane]
WORK = "checking listed statements in the candidate chunk rows of the book against the texts and the word layer, and correcting or keeping each with a reason, with deterministic self-checks"
g = _grant("writer"); eff = worker_block(M8)
PACK, ROWS = "Acts/fix_pass/packs/pack_%s.jsonl" % lane, "Acts/fix_pass/trial/rows_after_sign_rewrite.jsonl"
pack = [json.loads(l) for l in (SP / PACK).read_text(encoding="utf-8").splitlines()]
PINS = [(PACK, "READ whole, FIRST", "the items and their evidence"), (ROWS, "READ by script, only the rows the pack names", "the rows after the scripted sign rewrite"),
        ("Acts/Acts_rp.txt", "READ by verse", "RP"), ("Acts/Acts_sbl.txt", "READ by verse", "SBLGNT, with its signs in the bytes"), ("Acts/Acts_web_clean.txt", "READ by verse", "WEB"),
        ("Acts/fix_pass/tools/apply_fix_acts.py", "RUN in place; it writes only the --out file", "the applier"),
        ("Acts/tools/acts_lib.py", "IMPORTED by the tools", "the Acts witness loader"), ("../greek_substrate/tools/greek_lib.py", "IMPORTED by acts_lib; never run", "Greek helpers"),
        ("Acts/tools/run_validator_suite.py", "RUN on a private copy (writes <copy>.validator_report.json)", "the suite")] + [("Acts/tools/" + f, "run only by run_validator_suite.py", "suite member") for f in B.SUITE] + [
        ("Acts/lexical/lexical_layer.py", "RUN in place, its `verse` and `lemma` commands only", "the original-language layer (OW-45)"), ("Acts/lexical/MANIFEST.v1.json", "READ only through the layer", "the layer's digests"),
        ("Acts/lexical/acts_words.v1.jsonl", "READ only through the layer and the applier", "the layer's words"), ("Acts/lexical/acts_lemmas.v1.jsonl", "READ only through the layer", "the layer's lemmas")] + B.PINS_RUNNER
def build(dry):
    grant, rng, authority = g
    pins = PINS + common(grant, rng); rows, uses = ["| File | sha256 |", "|---|---|"], ["", "How each pinned file is used:", ""]
    for rel, use, why in pins:
        b = (SP / rel).read_bytes()
        if b"\r" in b: raise SystemExit("REFUSED: %s holds CR bytes" % rel)
        rows.append("| `SP\\%s` | `%s` |" % (rel.replace("/", "\\"), sha(b))); uses.append("- `SP\\%s`: %s; %s." % (rel.replace("/", "\\"), use, why))
    tpl = (HERE / "BRIEF_FX.template.md").read_text(encoding="utf-8")
    m = re.search(r"<!-- TASK %s -->\n(.*?)<!-- /TASK %s -->\n" % (lane, lane), tpl, re.S)
    if not m: raise SystemExit("REFUSED: no task section for %s" % lane)
    body = re.sub(r"\n<!-- TASK FX\d -->\n.*", "\n", tpl, flags=re.S)
    for k, v in {"{{TASK}}": m[1].rstrip("\n") + ("\n\n" + ADD.rstrip("\n") if ADD else ""), "{{LANE}}": lane, "{{ATTEMPT}}": attempt, "{{EXECUTION}}": attempt + "#e%d" % EX, "{{EFFICIENCY}}": eff, "{{OUT}}": str(out), "{{SPF}}": str(SP).replace("\\", "/"), "{{SP}}": str(SP),
                 "{{PINS}}": "\n".join(rows + uses), "{{COUNT}}": str(len(pack)), "{{ROWS}}": str(len({e["row"] for e in pack})), "{{BUDGET}}": BUDGET}.items():
        if k not in body: raise SystemExit("REFUSED: the template has no %s" % k)
        body = body.replace(k, v)
    if "{{" in body or "<!--" in body: raise SystemExit("REFUSED: unfilled placeholders or a section marker left")
    m2 = B.OTHER_BOOK.search(body)
    if m2: raise SystemExit("REFUSED: the brief names another book, %r (E-65)" % m2.group(0))
    data = body.encode("utf-8"); brief, mfile = HERE / ("BRIEF_%s%s.md" % (lane, TAG)), HERE / ("launch_message_%s%s.txt" % (lane, TAG))
    msg = MESSAGE.format(work=WORK, authority=authority, brief=str(brief), sha=sha(data), efficiency=eff, out=str(out))
    res = {"lane": lane, "out": str(out), "brief_sha256": sha(data), "brief_lines": body.count("\n"), "pins": len(pins), "message_sha256": sha(msg.encode("utf-8"))}
    if dry:
        if "--show" in sys.argv:
            d = Path(sys.argv[sys.argv.index("--show") + 1]); (d / brief.name).write_bytes(data); (d / mfile.name).write_bytes(msg.encode("utf-8"))
        return res
    for t in (brief, mfile):
        v = B.run("campaign/_inflight_pin_guard.py", "--book", "Acts", "--target", "Acts/fix_pass/tools/" + t.name)
        if v.get("verdict") != "CLEAR": raise SystemExit("REFUSED: pin guard %s" % json.dumps(v)[:300])
    write_once(brief, data); write_once(mfile, msg.encode("utf-8"))
    res["pin_check"] = B.run("campaign/_brief_pin_check.py", "--brief", str(brief)).get("verdict"); res["launch_check"] = B.run("campaign/_launch_message_check.py", "--book", "Acts", "--message", str(mfile)).get("verdict")
    return res
r = build("--dry-run" in sys.argv); print(json.dumps(r)); sys.exit(0 if "--dry-run" in sys.argv or (r["pin_check"], r["launch_check"]) == ("MATCH", "MATCH") else 1)
