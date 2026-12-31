import re, sys
from pathlib import Path
sp = Path(sys.argv[1]); t = (sp / "Mark/review/append_review_row.py").read_bytes().decode("utf-8")
t, a = re.subn(r"(?<![A-Za-z])Mark(?![A-Za-z])", "Luke", t); t, b = re.subn(r"\bmark_(?=review_attempt|reader)", "luke_", t)
left = [x for x in re.findall(r"\w*[Mm]ark\w*", t)]; print(a, b, "left:", left)
if not left:
    with open(sp / "Luke/review/append_review_row.py", "xb") as fh: fh.write(t.encode("utf-8"))
