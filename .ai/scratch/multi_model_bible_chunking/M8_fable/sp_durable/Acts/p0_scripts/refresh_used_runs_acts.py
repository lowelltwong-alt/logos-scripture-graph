"""Put into a copy of the writer template the 7-word runs that already stand in four or more rows of the landed parts, read
from check_landed_wording_acts.py (never typed), so that a later writer does not push one to ngram7's gate of ten rows.
Replaces the line "USED-RUNS: no part has landed yet." or the block already there. Refuses unless every example in the
brief still checks. Ported from Matt/p0_scripts/refresh_used_runs.v2.py. usage: refresh_used_runs_acts.py OUT_FILE"""
import json, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent; BK = HERE.parent; WL = BK / "writer_lanes"
sys.path.insert(0, str(HERE))
OUT = sys.argv.pop(1)
from check_brief_examples_acts import check  # noqa: E402
files = sorted((BK / "writer_landed").glob("W*/W*_rows.jsonl"))
if not files: sys.exit("REFUSED: no landed part")
r = subprocess.run([sys.executable, "-X", "utf8", "-B", str(WL / "check_landed_wording_acts.py"), *map(str, files), "--top", "400"],
                   capture_output=True, text=True, encoding="utf-8", stdin=subprocess.DEVNULL)
j = json.loads(r.stdout); runs = [x["run"] for x in j["watch_7_word_runs"]]
s = (WL / "BRIEF_W.template.md").read_bytes().decode("utf-8")
NONE, HEAD, TAIL = "USED-RUNS: no part has landed yet.\n", "USED-RUNS. These runs already stand in four or more rows of the parts landed so far", "End of the list of used runs.\n"
if s.count(NONE) + s.count(HEAD) != 1: sys.exit("REFUSED: the used-runs marker stands %d times" % (s.count(NONE) + s.count(HEAD)))
i, k = (s.index(NONE), s.index(NONE) + len(NONE)) if NONE in s else (s.index(HEAD), s.index(TAIL) + len(TAIL))
s = s[:i] + (HEAD + ", as the tool reads\nthem (lower case, no digits, no punctuation). Write none of them; say the same fact in other words:\n"
             + "".join("- %s\n" % x for x in runs) + TAIL if runs else NONE.replace("no part has landed yet", "no run stands in four or more rows of the %d parts landed so far" % len(files))) + s[k:]
n, bad = check(s)
if bad or not n: sys.exit("REFUSED: %d examples, false: %s" % (n, bad))
Path(OUT).write_bytes(s.encode("utf-8"))
print(json.dumps({"parts": [f.parent.name for f in files], "wording": j["verdict"], "runs": len(runs), "total": j["watch_7_word_runs_total"]}))
