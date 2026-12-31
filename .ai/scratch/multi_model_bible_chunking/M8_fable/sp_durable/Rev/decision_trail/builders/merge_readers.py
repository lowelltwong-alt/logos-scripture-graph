"""merge_readers.py NEW_BUILD FROZEN OUT --read REPORT... --words REPORT: entries any record reader has read are taken whole from FROZEN (the installed
record with the readers' own replacement words); every other entry from NEW_BUILD (the builder after the readers' class faults were fixed).
--words names the report whose replacement words must all stand in OUT (fixes to the rows' own reasons are not entry words and are left out).
Refuses if an entry mixes read and unread decisions or the two records do not hold the same entries in the same order."""
import json, sys
from pathlib import Path
a = sys.argv[1:]; N, Fz = (json.loads(Path(p).read_text(encoding="utf-8")) for p in a[:2]); out_p = a[2]
reads = a[a.index("--read") + 1:a.index("--words")]; words = a[a.index("--words") + 1:]
L = lambda p: json.loads(Path(p).read_text(encoding="utf-8"))
read = {f["decision_id"] for p in reads for r in [L(p)] for f in r["findings"]} | {x["decision_id"] for p in reads for x in L(p).get("records", [])}
ids = lambda e: set(e["decision_id"].split())
assert [sorted(ids(e)) for e in N["entries"]] == [sorted(ids(e)) for e in Fz["entries"]], "the two records do not hold the same entries in the same order"
out, took = [], 0
for n, f in zip(N["entries"], Fz["entries"]):
    i = ids(n); assert not (i & read) or i <= read, "an entry mixes read and unread decisions: %s" % n["decision_id"]
    out.append(f if i & read else n); took += bool(i & read)
N["entries"] = out; txt = json.dumps(N, ensure_ascii=False, indent=1)
W = [(x["id"], fx["new"]) for p in words for x in L(p)["findings"] if x["where"] != "reasons" for fx in x["fixes"]]
import re
W = [(i, re.sub(r" \(evidence: [^()]*\)$", "", w)) for i, w in W]   # the papers print a position as 'view (evidence: path)'; the record keeps the two apart
miss = [(i, w[:60]) for i, w in W if json.dumps(w, ensure_ascii=False)[1:-1] not in txt]; assert not miss, miss
Path(out_p).write_text(txt, encoding="utf-8", newline="\n"); print("entries", len(out), "| frozen (read by a reader):", took, "| words checked:", len(W))
