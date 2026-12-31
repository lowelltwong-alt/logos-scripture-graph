"""gen_addendum_5.v4.py from v3: the items name the record they quote (disputes.json) by path only. The record pins the digest of every routed-items file in its own inputs, so an item that pinned the
record's digest could never settle (each re-pin changes the record). usage: fix_add5_v4.py IN OUT"""
import sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
def rep(old, new):
    global t; assert t.count(old) == 1, old[:60]; t = t.replace(old, new)
rep('"entries": {"path": DIS, "sha256": H(DIS)}', '"entries": {"path": DIS, "note": "the quoted fields are in this record, which pins this file\'s digest among its inputs; so this file names the record by path only"}')
rep('v3: the id guard', 'v4: the record they quote is named by path only (it pins this file\'s digest among its inputs). v3: the id guard')
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(t); print("ok")
