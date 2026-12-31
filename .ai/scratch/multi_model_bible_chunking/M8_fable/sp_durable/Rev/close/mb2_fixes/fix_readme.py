"""README counts after DF-5 (boss ruling rev_merged_close_boss_mb2_a1): exact unique replacements, each measured from the
regenerated atlas header or records (rec/df/tally_delta.json, rec/df/readme_derived.py). usage: README_IN README_OUT"""
import sys, hashlib, json
R = [("95 unit records, 758 open-question records, 277 linkage records", "95 unit records, 772 open-question records, 280 linkage records"),
     ("33 high, 48 medium, 14 low.", "34 high, 47 medium, 14 low."),
     ("There are 758 open-question records:", "There are 772 open-question records:"),
     ("- 284 routed end-review items;", "- 298 routed end-review items;"),
     ("`campaign_wide` 101, `one_book` 492, `several_units` 44,", "`campaign_wide` 103, `one_book` 502, `several_units` 46,"),
     ("(10 such items)", "(17 such items)"),
     ("277 pairs of units are named together", "280 pairs of units are named together"),
     ("217 linked pairs differ", "220 linked pairs differ"),
     ("- 167 `real_distinction`: the difference stands after", "- 170 `real_distinction`: the difference stands after")]
t = open(sys.argv[1], encoding="utf-8", newline="").read(); assert hashlib.sha256(t.encode()).hexdigest().startswith("fe244719019b") and "\r" not in t
for a, b in R:
    assert t.count(a) == 1, a; t = t.replace(a, b)
open(sys.argv[2], "w", encoding="utf-8", newline="\n").write(t); print("README", hashlib.sha256(t.encode()).hexdigest()[:12], "replacements", len(R))
json.dump([{"find": a, "replace": b} for a, b in R], open("rec/df/readme/replacements.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
