import json, hashlib
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBN6\work"
OLD = ", so the onset holds (EXTRACTED)."
NEW = " (EXTRACTED). From that position I conclude that the onset holds (INFERRED)."
raw = open(W + "\\W6_rows.jsonl", "rb").read()
print("before sha256", hashlib.sha256(raw).hexdigest())
lines = raw.decode("utf-8").split("\n")
out = []
n_applied = 0
for l in lines:
    if l.strip():
        r = json.loads(l)
        if r["decision_id"] == "W6-001":
            assert r["device_notes"].count(OLD) == 1, "old not once in field"
            assert l.count(OLD) == 1, "old not once in raw line"
            l2 = l.replace(OLD, NEW)
            r2 = json.loads(l2)
            assert r2["device_notes"] == r["device_notes"].replace(OLD, NEW)
            assert all(r2[k] == r[k] for k in r if k != "device_notes")
            l = l2
            n_applied += 1
    out.append(l)
new = "\n".join(out).encode("utf-8")
assert b"\r" not in new
open(W + "\\W6_rows_corrected.jsonl", "wb").write(new)
print("applied", n_applied, "after sha256", hashlib.sha256(new).hexdigest(), "bytes", len(raw), "->", len(new))
