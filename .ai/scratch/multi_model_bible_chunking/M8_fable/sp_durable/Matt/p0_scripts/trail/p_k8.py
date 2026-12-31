"""P12: the top-level still_open item that names greek_lib.py also cites the tool by its full M8 path and sha256 (computed from the file), and its unchanged copy beside the trail.
usage: p_k8.py GEN_IN GEN_OUT (create-only)"""
import sys
t = open(sys.argv[1], encoding="utf-8").read()
old = '"still_open": ["%s: %s" % (x["id"], x["order"]) for x in Q if not x["decision_ids"]]'
new = '"still_open": [gl_cite("%s: %s" % (x["id"], x["order"])) for x in Q if not x["decision_ids"]]'
assert t.count(old) == 1, t.count(old); t = t.replace(old, new)
anchor = "doc = {\"schema\": \"m8_disputes.v1\""
assert t.count(anchor) == 1
fn = ('GL = Path(__file__).resolve().parents[3] / "greek_substrate" / "tools" / "greek_lib.py" if (Path(__file__).resolve().parents[3] / "greek_substrate").is_dir() else Path("../greek_substrate/tools/greek_lib.py").resolve()\n'
      'def gl_cite(s):\n'
      '    if "greek_lib.py" not in s: return s\n'
      '    return s + " (The tool: greek_substrate/tools/greek_lib.py, sha256 %s; an unchanged copy is saved as Matt/p0_scripts/greek_lib.py.)" % hashlib.sha256(Path("../greek_substrate/tools/greek_lib.py").read_bytes()).hexdigest()\n')
t = t.replace(anchor, fn + anchor)
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write(t); print("ok")
