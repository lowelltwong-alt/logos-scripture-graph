import re, sys
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding="utf-8")
for b in re.split(r"\n## ", t)[1:]:
    h, *r = b.split("\n"); body = " ".join(x for x in r if x and not x.startswith("Record:") and not x.startswith("- ")); n = len(re.findall(r"[.!?](?=\s|$)", body)); print(n, "sentences", len(body.split()), "words |", h[:70])
