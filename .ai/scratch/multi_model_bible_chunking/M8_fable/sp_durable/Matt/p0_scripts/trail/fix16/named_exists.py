"""named_exists.py SP_MATT FILE.json... : every decision_trail/... path named in the text of these files must exist in the book's folder"""
import re,sys
from pathlib import Path
B=Path(sys.argv[1]); bad=0; seen=set()
for f in sys.argv[2:]:
    for p in set(re.findall(r'(?:decision_trail|fable_end_review|review)/[A-Za-z0-9_./\-]+\.(?:jsonl|json|md|txt|py)', Path(f).read_text(encoding="utf-8"))):
        seen.add(p)
        if not (B/p).is_file(): bad+=1; print("MISSING",p,"in",Path(f).name)
print("paths",len(seen),"missing",bad)
