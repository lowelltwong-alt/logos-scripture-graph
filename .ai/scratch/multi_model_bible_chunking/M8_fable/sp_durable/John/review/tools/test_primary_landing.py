"""Fixture test of make_primary_landing.py (John): one good deliverable must land with no problem; each must-fail variant
must raise its own problem. Writes only under the directory given by --tmp.

usage: test_primary_landing.py --tmp DIR
"""
import argparse
import copy
import hashlib
import json
import subprocess
import unicodedata
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
BK = HERE.parents[1]
TOOL = HERE / "make_primary_landing.py"
ROWS_SHA = "06b273e918598d9832c6b6cdfd3fc97c97e1a36241a3ce5eb69cd611a92e61c4"


def run(dl, tmp, name):
    fx = tmp / (name + ".json")
    fx.write_bytes((json.dumps(dl, ensure_ascii=False) + "\n").encode("utf-8"))
    out = tmp / (name + ".row.json")
    r = subprocess.run([sys.executable, "-B", str(TOOL), "--lane", "OL", "--cluster", "c13", "--agent-id", "fixture",
                        "--tokens", "1", "--tool-uses", "1", "--duration-ms", "1", "--outcome", "fixture",
                        "--summary", "fixture", "--out", str(out), "--file", str(fx)],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise SystemExit("tool failed on %s: %s" % (name, r.stderr[-400:]))
    return json.loads(out.read_text(encoding="utf-8"))["orchestrator_verification"]["problems"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tmp", required=True)
    tmp = Path(ap.parse_args().tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    plan = json.loads((BK / "review_clusters.json").read_text(encoding="utf-8"))
    c = {x["id"]: x for x in plan["clusters"]}["c13"]
    ext = (BK / "review" / "primaries" / "extracts" / "extract_c13.json").read_bytes()
    rp = dict(x.split("\t", 1) for x in (BK / "John_rp.txt").read_text(encoding="utf-8").splitlines() if "\t" in x)
    g = " ".join(rp["John.17.1"].split()[:3]).rstrip(",.;·")
    chk = [{"check": "step %d" % n, "result": "at 17:1 the RP line reads %s and the row cites rp:John.17.1" % g}
           for n in range(1, 6)]
    sk = " ".join("".join(ch for ch in unicodedata.normalize("NFD", w) if unicodedata.category(ch) != "Mn")
                  .casefold().replace("\u03c2", "\u03c3") for w in g.split())
    items = [{"row_id": r, "verdict": "support", "claim": "the seam at 17:1 holds", "tier": "MEASURED",
              "decision": "keep", "both_sides": "16:33 closes the discourse; 17:1 opens the prayer",
              "checks": copy.deepcopy(chk), "evidence": ["rp:John.17.1 %s" % g, "skeleton tokens %s (MEASURED)" % sk]} for r in c["row_ids"]]
    good = {"attempt_id": "john_primary_ol_c13_a1", "execution_id": "john_primary_ol_c13_a1#e1", "book": "John",
            "role": "primary_OL", "cluster": "c13", "model_ordered": "claude-opus-5-5 (grader_fallback, OW-25)",
            "rows_file": {"path": "John/fixup/draft_rows_fixup4_applied.jsonl", "sha256": ROWS_SHA},
            "extract": {"path": "x", "sha256": hashlib.sha256(ext).hexdigest(), "row_line_sha256_confirmed": True},
            "artifacts_reviewed": [], "rows_reviewed": list(c["row_ids"]), "items": items,
            "target_answers": [{"target": t, "rows": [], "follows_disposition": True, "evidence": ["17:1"]}
                               for t in c["scrutiny_targets"]],
            "tool_runs": [{"tool": "run_validator_suite.py", "rc": 0}, {"tool": "work/collate.py", "rc": 0}],
            "greek_collation": {"strings_checked": 9, "all_found": True, "method": "fixture"},
            "summary": {"supports": len(items), "challenges": 0, "by_severity": {"high": 0, "medium": 0, "low": 0}},
            "unresolved_uncertainty": [], "e19_selfreport": "fixture", "limit": "fixture"}
    results = {"good": run(good, tmp, "good")}
    if results["good"]:
        raise SystemExit("FAIL good fixture: %s" % results["good"])
    must = {}
    v = copy.deepcopy(good)
    for c2 in v["items"][0]["checks"]:
        c2["result"] = "ok"
    must["stamp_checks"] = (v, "checks are stamps or under 25 characters")
    v = copy.deepcopy(good)
    v["items"][1]["evidence"] = ["the row is fine"]
    must["support_no_verse"] = (v, "a support whose evidence names no verse")
    v = copy.deepcopy(good)
    v["tool_runs"] = [{"tool": "work/collate.py"}]
    must["no_suite_run"] = (v, "tool_runs must name the validator suite")
    v = copy.deepcopy(good)
    v["items"][2]["evidence"].append("λόγος ἐστὶν ἀληθινός ἀεί")
    must["fabricated_greek"] = (v, "Greek phrase not in RP or SBLGNT")
    must["false_selfreport"] = (v, "a false self-report")
    v = copy.deepcopy(good)
    v["items"][0]["evidence"].append("skeleton tokens \u03bb\u03bf\u03b3\u03bf\u03c3 \u03b1\u03b5\u03b9")
    must["fabricated_skeleton"] = (v, "Greek phrase not in RP or SBLGNT")
    v = copy.deepcopy(good)
    v["items"][3]["checks"] = v["items"][3]["checks"][:3]
    must["short_of_steps"] = (v, "3 checks for a 5-step lens")
    v = copy.deepcopy(good)
    for c2 in v["items"][0]["checks"]:
        c2["result"] = "no cross-book link is asserted or used by this row, and the tier words fit its evidence"
    must_pass = {"substantive_no_verse": v}
    fails = []
    for name, dl in must_pass.items():
        p = run(dl, tmp, name)
        results[name] = p
        if p:
            fails.append(name)
    for name, (dl, want) in must.items():
        p = run(dl, tmp, name)
        results[name] = p
        if not any(want in x for x in p):
            fails.append(name)
    print(json.dumps({"verdict": "ALL_PASS" if not fails else "FAIL", "failed": fails, "vectors": len(must) + len(must_pass) + 1,
                      "problems_seen": {k: len(v) for k, v in results.items()}}))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
