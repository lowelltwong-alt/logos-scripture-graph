"""R207 change record: v3 -> v4 of shown_before, every per-reader number that changed, the no-reader list before and after, and the reproduction of v3 by seen6.py.
usage (from SP): mk_r207_changes.py V3.json V4.json REPRO_V3_BY_SEEN6.json OUT.json (create-only)"""
import hashlib, json, sys
from pathlib import Path
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest(); a, b = (json.loads(Path(p).read_text(encoding="utf-8")) for p in sys.argv[1:3])
num = [{"reader": r, "field": f, "v3": a["readers"][r].get(f), "v4": b["readers"][r].get(f)} for r in b["readers"] for f in b["readers"][r] if f not in ("shown_places", "division_files", "shown_by_way") and a["readers"][r].get(f) != b["readers"][r].get(f)]
num += [{"reader": r, "field": "shown_by_way/" + w, "v3": a["readers"][r]["shown_by_way"].get(w), "v4": b["readers"][r]["shown_by_way"].get(w)} for r in b["readers"] for w in set(a["readers"][r]["shown_by_way"]) | set(b["readers"][r]["shown_by_way"]) if a["readers"][r]["shown_by_way"].get(w) != b["readers"][r]["shown_by_way"].get(w)]
sp = [{"reader": r, "place": p, "v3": a["readers"][r]["shown_places"].get(p), "v4": b["readers"][r]["shown_places"].get(p)} for r in b["readers"] for p in set(a["readers"][r]["shown_places"]) | set(b["readers"][r]["shown_places"]) if a["readers"][r]["shown_places"].get(p) != b["readers"][r]["shown_places"].get(p)]
n3, n4 = a["drawn_first_by_no_reader"], b["drawn_first_by_no_reader"]
rep = {"schema": "m8_matt_shown_before_changes.v1", "ruling": "R207", "v3": {"path": "decision_trail/readers/shown_before.v3.json", "sha256": sha(sys.argv[1])}, "v4": {"path": "decision_trail/readers/shown_before.v4.json", "sha256": sha(sys.argv[2])},
       "v3_reproduced_by": {"script": "p0_scripts/trail/seen6.py", "final_rows": "review/r1/rows_fixed.b8.jsonl (also b5, b6, b7: same bytes)", "output_sha256": sha(sys.argv[3]), "equals_v3": sha(sys.argv[3]) == sha(sys.argv[1])},
       "numbers_changed": num, "shown_places_changed": sp, "readers_unchanged": [r for r in b["readers"] if a["readers"][r] == b["readers"][r]],
       "drawn_first_by_no_reader": {"v3": len(n3), "v4": len(n4), "left_the_list": sorted(set(n3) - set(n4)), "joined_the_list": sorted(set(n4) - set(n3))},
       "drawn_first_only_by_readers_who_had_been_shown_it": {"v3": [o["break"] for o in a["drawn_first_only_by_readers_who_had_been_shown_it"]], "v4": [o["break"] for o in b["drawn_first_only_by_readers_who_had_been_shown_it"]]},
       "record_strings_citing_shown_before": "not edited (R207); they cite v3, and the closing notes and v4 carry the correction"}
Path(sys.argv[4]).open("x", encoding="utf-8", newline="\n").write(json.dumps(rep, ensure_ascii=False, indent=1) + "\n")
print(len(num), "numbers changed;", len(sp), "shown places changed; unchanged readers:", rep["readers_unchanged"]); print(rep["drawn_first_by_no_reader"], rep["v3_reproduced_by"]["equals_v3"])
