"""Refuse a putl list whose destination names the campaign would read as a reader record (gen_decision_index.RECORDS, read from the installed file, not copied): a new file under
sp_durable/<book>/ whose path matches review.json, confirm*.json, review/**/review*.json, review/**/confirm*.json, decision_trail/readers/**/review*.json or decision_trail/readers/**/confirm*.json
must not be filed unless it really is such a record. usage: record_name_guard.py GEN_DECISION_INDEX.py PUTL_LIST [--allow DEST ...]   (exit 1 and names each hit)"""
import ast, fnmatch, re, sys
from pathlib import PurePosixPath
src = open(sys.argv[1], encoding="utf-8").read(); allow = set(sys.argv[sys.argv.index("--allow") + 1:]) if "--allow" in sys.argv else set()
pats = next(ast.literal_eval(n.value) for n in ast.walk(ast.parse(src)) if isinstance(n, ast.Assign) and any(getattr(t, "id", "") == "RECORDS" for t in n.targets))
def hit(dest):
    p = PurePosixPath(dest)
    for pat in pats:
        if "**/" in pat:
            head, tail = pat.split("**/", 1)
            if dest.startswith(head) and fnmatch.fnmatch(p.name, tail): return pat
        elif "/" not in pat and len(p.parts) == 1 and fnmatch.fnmatch(p.name, pat): return pat
        elif fnmatch.fnmatch(dest, pat): return pat
    return None
bad = 0
for l in open(sys.argv[2], encoding="utf-8"):
    if not l.strip(): continue
    dest = l.split()[-1]; h = hit(dest)
    if h and dest not in allow: bad += 1; print("REFUSED %s: the campaign reads it as a reader record (%s)" % (dest, h))
print("record_name_guard:", "CLEAR" if not bad else "%d refused" % bad, "| patterns", pats); sys.exit(1 if bad else 0)
