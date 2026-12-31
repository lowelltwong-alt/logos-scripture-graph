"""Make Acts' find-test brief template from Luke's (Luke/review/BRIEF_FIND.template.md, read only): the book's name is the only change.
usage (from SP): port_find.py OUT.md"""
import hashlib, re, sys
from pathlib import Path
src = Path("Luke/review/BRIEF_FIND.template.md"); s = src.read_text(encoding="utf-8"); h = hashlib.sha256(src.read_bytes()).hexdigest()
n = s.count("Luke"); s = s.replace("Luke", "Acts"); assert "\r" not in s and "luke" not in s.lower()
s = "<!-- made from Luke/review/BRIEF_FIND.template.md sha256 %s by Acts/fix_pass/tools/port_find.py: 'Luke' became 'Acts' %d times, nothing else changed -->\n" % (h, n) + s
Path(sys.argv[1]).write_bytes(s.encode("utf-8")); print("written", len(s), hashlib.sha256(s.encode("utf-8")).hexdigest()[:12], "replaced", n, "slots", sorted(set(re.findall(r"\{\{[A-Z_]+\}\}", s))))
