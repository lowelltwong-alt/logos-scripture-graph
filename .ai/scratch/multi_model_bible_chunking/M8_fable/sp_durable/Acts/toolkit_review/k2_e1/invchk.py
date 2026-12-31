"""Read-only check of acts_device_inventory.json facts that ngram7.py's contract depends on. Prints counts only."""
import json
from k2paths import P, out_utf8
out_utf8()
inv = json.loads(open(P["inv"][0], encoding="utf-8").read())
f = inv["formulae"]
us = [k for k in f if "_" in k]
print("formula_keys", len(f), "with_underscore", len(us))
for k in ("year_word_but_not_a_dateline", "calendar_dates_not_datelines", "month_or_day_word_not_a_date",
          "month_or_day_substring_artifacts"):
    print("toplevel", k, k in inv)
a = inv.get("attribution") or {}
g, e = a.get("greek"), a.get("english")
print("attr types", type(g).__name__, type(e).__name__, "len greek", len(g or ""), "len english", len(e or ""))
print("greek_line_contains_licences", "Robinson-Pierpont Byzantine Textform (Unlicense)" in (g or ""), "SBLGNT (CC BY 4.0)" in (g or ""))
c = inv.get("citation_sweep_constants") or {}
print("csc keys", len(c), "DEVICE_NO_ONSET", c.get("DEVICE_NO_ONSET"))
print("pairs", sorted(k for k in c if k.endswith("_PAIRS") and not k.endswith("_SBL_ONLY_PAIRS")))
