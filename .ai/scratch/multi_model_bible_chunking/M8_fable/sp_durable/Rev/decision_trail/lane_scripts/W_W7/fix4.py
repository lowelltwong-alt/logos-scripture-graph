p = "rows_w7.py"; s = open(p, encoding="utf-8").read()
for a, b, n in [("At 14:14 {R(14,14,0,4)} heads a new vision of a seated figure", "At 14:14 {R(14,14,0,2)} heads a new vision of a seated figure", 1),
                ("is a VISION site listed in strategy_plan_Rev.json as an onset site (EXTRACTED)", "is a VISION site in rev_device_inventory.json (EXTRACTED)", 1)]:
    c = s.count(a); assert c == n, (a, c); s = s.replace(a, b)
open(p, "w", encoding="utf-8", newline="\n").write(s); print("ok")
