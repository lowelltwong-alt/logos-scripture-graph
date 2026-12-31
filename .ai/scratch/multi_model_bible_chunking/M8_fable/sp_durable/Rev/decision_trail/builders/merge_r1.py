"""merge_r1.py NEW_BUILD FROZEN OUT REPORT...: entries a record reader has read and corrected are taken whole from FROZEN (the installed record plus that
reader's own replacement words); every other entry from NEW_BUILD (the builder after the reader's class faults were fixed). Refuses if an entry mixes
read and unread decisions, if the entry sets differ, or if any of the reader's new words is missing."""
import json, sys
from pathlib import Path
N, Fz = (json.loads(Path(p).read_text(encoding="utf-8")) for p in sys.argv[1:3]); reps = [json.loads(Path(p).read_text(encoding="utf-8")) for p in sys.argv[4:]]
read = {f["decision_id"] for r in reps for f in r["findings"]} | {x["decision_id"] for r in reps for x in r.get("records", [])}
ids = lambda e: set(e["decision_id"].split())
assert [sorted(ids(e)) for e in N["entries"]] == [sorted(ids(e)) for e in Fz["entries"]], "the two records do not hold the same entries in the same order"
out, took = [], 0
for n, f in zip(N["entries"], Fz["entries"]):
    i = ids(n); assert not (i & read) or i <= read, "an entry mixes read and unread decisions: %s" % n["decision_id"]
    out.append(f if i & read else n); took += bool(i & read)
N["entries"] = out; txt = json.dumps(N, ensure_ascii=False, indent=1)
miss = [(x["id"], fx["new"][:60]) for r in reps for x in r["findings"] for fx in x["fixes"] if json.dumps(fx["new"], ensure_ascii=False)[1:-1] not in txt]
assert not miss, miss
Path(sys.argv[3]).write_text(txt, encoding="utf-8", newline="\n"); print("entries", len(out), "| taken from the corrected record:", took, "| reader words all present:", sum(len(x["fixes"]) for r in reps for x in r["findings"]))
