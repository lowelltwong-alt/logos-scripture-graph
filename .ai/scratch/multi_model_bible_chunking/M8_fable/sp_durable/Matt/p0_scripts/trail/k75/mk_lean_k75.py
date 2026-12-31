"""build_lean_launch.v9.py from v8: K75, one passage that was not a hard decision (032, 6:16-18), so part A only. usage: mk_lean_k75.py V8 OUT (create-only)"""
import sys
s = open(sys.argv[1], encoding="utf-8", newline="").read()
def r(a, b):
    global s
    assert s.count(a) == 1, a; s = s.replace(a, b)
r('"""v8 (mk_lean_k74.py):', '"""v9 (mk_lean_k75.py): K75, the one passage without a dispute (032) that a reader in force must grade; part A only. v8 (mk_lean_k74.py):')
r('choices=["K74"]', 'choices=["K75"]')
r('me = {"hard": me["decisions"], "sample": [],', 'me = {"hard": [], "sample": me["decisions"],')
i = s.index('note = ('); j = s.index('\n', i)
s = s[:i] + 'note = "It is a sample unit: one of the %d units that were not hard decisions. It has no entry and no story, so give it part A only. The viewer says so in those two parts; read the other five all the same. If its reasons hold a false statement, report it in `row_statements_false`, not as a fault of an entry." % (len(R) - len(json.loads((SP / "Matt/disputes.json").read_text(encoding="utf-8"))["entries"]))' + s[j:]
open(sys.argv[2], "x", encoding="utf-8", newline="").write(s); print("ok")
