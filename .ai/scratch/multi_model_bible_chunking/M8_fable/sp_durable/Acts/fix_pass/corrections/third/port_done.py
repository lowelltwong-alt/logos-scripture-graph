"""Make the third round's three tools from the filed ones by exact replacement: generator v4 (also writes earlier_find_tests), the find-test block maker v2 (takes the test's name, the order of the lookups and an optional note) and the settings maker v5 (filed paths only, plus the limit about the two find tests). usage: port_done.py MKCFG4 OUTDIR (from sp_durable)"""
import sys
from pathlib import Path
S = Path("Acts/fix_pass/corrections/second"); O = Path(sys.argv[2]); rd = lambda p: Path(p).read_text(encoding="utf-8")  # noqa: E731
def rep(t, *prs):
    for a, b in prs:
        assert t.count(a) == 1, (t.count(a), a); t = t.replace(a, b)
    return t
def put(n, t): (O / n).write_bytes(t.encode("utf-8")); print(n, len(t))
put("gen_reader_test_acts_v4.py", rep(rd(S / "gen_reader_test_acts_v3.py"),
 ('if cfg.get("find_test"): T["find_test"] = load(cfg["find_test"])\n', 'if cfg.get("find_test"): T["find_test"] = load(cfg["find_test"])\nif cfg.get("earlier_find_tests"): T["earlier_find_tests"] = load(cfg["earlier_find_tests"])\n'),
 ('"find_test": path or null,\n', '"find_test": path or null, "earlier_find_tests": path of a list, or left out,\n')))
t = rd(S / "mk_ft_block.py")
t = rep(t, ("Usage: mk_ft_block.py OUT.json (create-only, from sp_durable)", "Usage: mk_ft_block_v2.py NAME ORDER_FILE OUT.json (create-only, from sp_durable); NAME is FT1 or FT2, ORDER_FILE holds the lookups in the order they were run"),
 ('R = "Acts/decision_trail/find_tests/FT1/"\n', 'N, order = sys.argv[1], Path(sys.argv[2]).read_text(encoding="utf-8").strip(); R = "Acts/decision_trail/find_tests/" + N + "/"\n'),
 ('R + "find_test_FT1.json").read_bytes()', 'R + "find_test_" + N + ".json").read_bytes()'), ('R + "verify_FT1.json").read_text', 'R + "verify_" + N + ".json").read_text'),
 ('"record": R + "find_test_FT1.json"', '"record": R + "find_test_" + N + ".json"'), ('Acts/review/BRIEF_FIND_FT1.md; the last', 'Acts/review/BRIEF_FIND_" + N + ".md; the last'),
 ('(" + R + "verify_FT1.json): "', '(" + R + "verify_" + N + ".json): "'), ('the list of the hardest, the page of 028, its open items and its trail. Its own', '" + order + ". Its own'), ("open(sys.argv[1]", "open(sys.argv[3]"))
put("mk_ft_block_v2.py", t)
t = rd(sys.argv[1])
t = rep(t, ("mkcfg4.py OUT.json", "mkcfg5.py OUT.json"), ('if early: c["earlier_find_tests"] = early\n', 'if early: c["earlier_find_tests"] = early\nfor k, v in c["later_answers"].items():\n    assert Path(k).read_bytes() == Path(v["file"]).read_bytes() if Path(v["file"]).exists() else Path(k).exists(), k\n    v["file"] = k\n'),
 ('Path(out).write_bytes(', 'L.append("The find test was run twice, each time by a new finder on the page as it then stood, and its limit of three lookups was not met either time: four lookups in the first (FT1) and four in the second (FT2), after the page was corrected (ruling R275). Both finders reached the hardest passage and said why it was decided so. No third test is made.")\nPath(out).write_bytes('))
put("mkcfg5.py", t)
