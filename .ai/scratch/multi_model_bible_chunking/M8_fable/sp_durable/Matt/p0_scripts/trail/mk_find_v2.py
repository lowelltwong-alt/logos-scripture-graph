"""review/build_find_launch.v2.py from review/build_find_launch.py: the finder is also given campaign/decision_index/GLOSSARY.v1.md (the orchestrating session's answer (b), 2026-12-22;
the check is changed to accept it in find_test.given). usage: mk_find_v2.py SP OUT (create-only)"""
import sys
from pathlib import Path
t = (Path(sys.argv[1]) / "Matt/review/build_find_launch.py").read_text(encoding="utf-8")
old = '(a.index, "the index, read through that script; do not print it whole. A script of your own may search it to check your quotes")'
assert t.count(old) == 1; t = t.replace(old, old + ', ("campaign/decision_index/GLOSSARY.v1.md", "READ whole: what the words and columns of the lookup script mean")')
old2 = "with Matthew's launch helpers (build_reader_launch) and the campaign's launch check."; assert t.count(old2) == 1
t = t.replace(old2, old2 + " v2 (mk_find_v2.py): the glossary beside the lookup script is also given.")
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
