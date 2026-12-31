"""Quantify one E-65 blind spot from a pinned file: integers >= 100 anywhere in acts_device_inventory.json (one of the
seven Acts JSON files whose integers the floor subtracts from the predecessor set). Read-only; prints counts."""
import json
from k2paths import P, out_utf8
out_utf8()
inv = json.loads(open(P["inv"][0], encoding="utf-8").read())
s = set()
def walk(v):
    if isinstance(v, dict):
        for x in v.values():
            walk(x)
    elif isinstance(v, list):
        for x in v:
            walk(x)
    elif isinstance(v, int) and not isinstance(v, bool):
        s.add(v)
walk(inv)
big = sorted(x for x in s if x >= 100)
print("distinct_ints", len(s), "ints_ge_100", len(big), "of_100_to_999", len([x for x in big if x < 1000]),
      "max", max(big) if big else None)
for probe in (433, 430, 879, 878, 437, 404, 303, 260, 357, 1071, 1151, 1364):
    print("probe", probe, probe in s)
