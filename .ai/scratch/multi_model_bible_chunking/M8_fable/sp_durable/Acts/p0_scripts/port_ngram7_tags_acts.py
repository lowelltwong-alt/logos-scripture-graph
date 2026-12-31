"""Port the coordinating session's ruling R1 on Strong's-number lists (E-109) to Acts' ngram7.py: the five exact-once edits
of Mark's own generator (Mark/phase0_records/orchestrator/ngram7/mk_ngram7.py), read from that file and not retyped, with
the book name changed and Mark's count left out (E-65: it describes another book, and Matthew's selfcheck caught it there).
The test is Matthew's with the names changed. usage: port_ngram7_tags_acts.py SP OUT_DIR   (writes drafts only)"""
import ast, hashlib, re, sys
from pathlib import Path
SP, OUT = Path(sys.argv[1]), Path(sys.argv[2])
sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
gen = (SP / "Mark/phase0_records/orchestrator/ngram7/mk_ngram7.py").read_bytes().decode("utf-8").replace("\r\n", "\n")
E = next(ast.literal_eval(n.value) for n in ast.parse(gen).body if isinstance(n, ast.Assign) and n.targets[0].id == "E")
raw = (SP / "Acts/tools/ngram7.py").read_bytes()
t = raw.decode("utf-8")
if not sha(raw).startswith("065f20cb4883"): raise SystemExit("REFUSED: Acts' ngram7.py changed")
mt = (SP / "Matt/tools/ngram7.py").read_bytes().decode("utf-8")
i = mt.index("Matt tag values (2026-12-14"); note = mt[i:mt.index("_test_ngram7_tags_matt.py.", i) + len("_test_ngram7_tags_matt.py.")]
for n, (x, y) in enumerate(E):
    if t.count(x) != 1: raise SystemExit("REFUSED: edit %d matches %d" % (n, t.count(x)))
    if "Mark tag values (" in y:                      # the docstring note: Matthew's wording, which carries no other book's count
        a = y.index("Mark tag values ("); b = y.index("_test_ngram7_tags.py.", a) + len("_test_ngram7_tags.py.")
        y = y[:a] + note + y[b:]
    y = y.replace("Mark tag values", "Acts tag values").replace("Matt tag values", "Acts tag values").replace("_test_ngram7_tags_matt.py", "_test_ngram7_tags_acts.py")
    t = t.replace(x, y)
s = (SP / "Matt/tools/_test_ngram7_tags_matt.py").read_bytes().decode("utf-8")
s2 = s.replace("_test_ngram7_tags_matt", "_test_ngram7_tags_acts").replace("matt_lib", "acts_lib").replace("matt_device", "acts_device")
s2 = re.sub(r"\bMatthew's\b", "Acts'", s2); s2 = re.sub(r"\bMatthew\b", "Acts", s2); s2 = re.sub(r"\bMatt\b", "Acts", s2)
for name, txt in (("ngram7.py", t), ("_test_ngram7_tags_acts.py", s2)):
    if "\r" in txt: raise SystemExit("CR")
    compile(txt, name, "exec"); (OUT / name).write_bytes(txt.encode("utf-8")); print(name, sha(txt.encode("utf-8")))
print("residue", [l[:140] for f in (t, s2) for l in f.split("\n") if re.search(r"(?i)\bmatt|\bmark\b", l)])
