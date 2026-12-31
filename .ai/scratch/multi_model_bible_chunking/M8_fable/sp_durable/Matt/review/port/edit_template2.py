"""Step 4: no real place of Matthew stands in the brief as an example of form, since an example can steer a reader (candidate lesson 1, the 5:1 example)."""
from pathlib import Path
p = Path(__file__).resolve().parent / "BRIEF_READER.template.md"; t = p.read_text(encoding="utf-8")
for old, new, n in [
    ('"seams": ["7:30/7:31", "8:9/8:10"], "unsure": ["8:13/8:14"]}`', '"seams": ["C:V/C:V", "C:V/C:V"], "unsure": ["C:V/C:V"]}`, with real numbers, such as `9:99/10:1`', 1),
    ('`["Matt.8.14-Matt.8.17", "Matt.8.18-Matt.8.21"]`', '`["Matt.C.V-Matt.C.V", "Matt.C.V-Matt.C.V"]`', 1),
    ('"M8-Matt-050"', '"M8-Matt-nnn"', 2), ('"M8-Matt-051"', '"M8-Matt-nnn"', 1), ('"M8-Matt-052"', '"M8-Matt-nnn"', 1),
    ('verse 4:12`', 'verse C:V`', 1), ('`... word G5503` prints', '`... word Gnnnn` prints', 1), ('{"packet": 5,', '{"packet": nn,', 1)]:
    c = t.count(old)
    if c != n: raise SystemExit("REFUSED: %d not %d of: %s" % (c, n, old))
    t = t.replace(old, new)
p.write_bytes(t.encode("utf-8")); print("ok", len(t))
