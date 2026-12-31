"""Refuse a ruling cited by a made-up label. The coordinator's rulings are headed '## R<number>.' in ORCHESTRATOR_RULINGS.md;
a label like 'R-680' (a line number) is not one. usage: rule_cite_check.py FILE...  -> rc 1 and the lines if any file cites 'ruling R-<n>'"""
import re, sys
bad = []
for f in sys.argv[1:]:
    for n, l in enumerate(open(f, encoding="utf-8", errors="replace"), 1):
        if re.search(r"(?:ruling|rule)\s+R-\d+", l) and "label taken from a line number" not in l and "had first cited it as" not in l:
            bad.append("%s:%d" % (f, n))
print("bad citations:", len(bad), bad[:5]); sys.exit(1 if bad else 0)
