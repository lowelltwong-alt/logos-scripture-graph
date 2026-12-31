"""Write PORT_RECORD.v2.json for Acts' candidate layer tool: v1's one BOOKS row plus the selftest-only option.
Every digest and result is read from disk. usage: mk_port_record_v2_acts.py SP TOOL CASES_DIR WORDING_OUT PATCH TEST OUT"""
import difflib, hashlib, json, sys
from pathlib import Path

SP, TOOL, CASES, WORD, PATCH, TEST, OUT = map(Path, sys.argv[1:8])
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
v1p = SP / "Acts/lexical_port/PORT_RECORD.v1.json"
v1 = json.loads(v1p.read_text(encoding="utf-8"))
old = SP / "Acts/lexical_port/lexical_layer.py"
if sha(old) != v1["candidate"]["sha256"]: sys.exit("REFUSED: the installed candidate is not v1's")
rev = SP / v1["source"]["file"].replace("sp_durable/", "", 1)
if sha(rev) != v1["source"]["sha256"]: sys.exit("REFUSED: Rev's tool moved")
cases = json.loads((CASES / "cases.json").read_text(encoding="utf-8"))
if any(not c["ok"] for c in cases): sys.exit("REFUSED: a case is BAD")
res = json.loads((CASES / "declared/selftest_result.json").read_text(encoding="utf-8"))
if res["tool_sha256"] != sha(TOOL): sys.exit("REFUSED: the cases ran on other bytes")
strict = json.loads((CASES / "no_flag/selftest_result.json").read_text(encoding="utf-8"))
a, b = (p.read_text(encoding="utf-8").splitlines() for p in (rev, TOOL))
ops = [o for o in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if o[0] != "equal"]
mk = lambda d: {p.name: sha(p) for p in sorted((CASES / d).iterdir())}  # noqa: E731
if mk("declared/build1") != mk("declared/build2"): sys.exit("REFUSED: builds differ")
rec = {
    "schema": "m8_acts_lexical_port_record.v2", "status": "CANDIDATE (not installed as the layer; blind checks before install)",
    "supersedes": {"file": "sp_durable/Acts/lexical_port/PORT_RECORD.v1.json", "sha256": sha(v1p), "candidate_sha256": v1["candidate"]["sha256"]},
    "source": v1["source"],
    "candidate": {"file": "sp_durable/Acts/lexical_port/lexical_layer.py", "sha256": sha(TOOL), "size": TOOL.stat().st_size},
    "departure": {
        "what": "an Acts-only, selftest-only option, --accept-unaligned Acts.24.7=13; it departs from the rule 'per-book copy, BOOKS rows only'",
        "authority": "the main session's message to Acts (local_f077ec81-ff5c-48f2-8473-8241f49e34e1), 2026-12-14, tier REPORTED: build the option 'in Acts' copy only', with six limits",
        "limits_as_built": [
            "names one verse and its exact word count; the selftest fails if any other word is unaligned, if the count is not 13, or if the verse aligns after all",
            "no default and no wildcard; without the flag the selftest still fails",
            "the result is PASS_WITH_DECLARED_GAP, never PASS, and the verdict line prints the verse, the count and the reason",
            "arms prove each failure: nine inside the selftest, and the end-to-end cases listed here",
            "owed: the writer brief (drafted) and both readers' extracts (not built yet) say that 24:7 has no lexical data and that a writer's own parsing there is INFERRED",
            "owed: the blind checks cover the option, and the install receipt records this departure and cites the message"],
        "patch": {"file": "sp_durable/Acts/p0_scripts/" + PATCH.name, "sha256": sha(PATCH)},
        "diff_against_rev": {"hunks": len(ops), "rev_lines_replaced": sum(o[2] - o[1] for o in ops), "lines_in_their_place": sum(o[4] - o[3] for o in ops)},
        "products_unchanged": "words and lemmas carry the same bytes as under v1's candidate; only the manifest's tool_sha256 differs"},
    "products": mk("declared/build1"),
    "selftest": {"strict": {"result": strict["result"], "failed": [c["check"] for c in strict["checks"] if c["result"] == "FAIL"],
                            "flags": "--accept-undecoded COND-K --accept-undecoded N-ASM-S"},
                 "declared": {"result": res["result"], "verdict": res["verdict"], "checks": len(res["checks"]),
                              "flags": "--accept-undecoded COND-K --accept-undecoded N-ASM-S --accept-unaligned Acts.24.7=13"}},
    "cases": {"test": {"file": "sp_durable/Acts/p0_scripts/" + TEST.name, "sha256": sha(TEST)},
              "run": [{k: c[k] for k in ("case", "ok", "rc", "result", "failed_checks")} for c in cases]},
    "wording_test": {"tier": "MEASURED", "file": "sp_durable/Acts/lexical_port/wording_test.v1.txt", "sha256": sha(WORD),
                     "verdict": WORD.read_text(encoding="utf-8").rstrip("\n").split("\n")[-1]},
}
with open(OUT, "xb") as fh: fh.write((json.dumps(rec, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(OUT.name, sha(OUT), "hunks", len(ops), rec["wording_test"]["verdict"], "cases", len(cases), "|", res["verdict"])
