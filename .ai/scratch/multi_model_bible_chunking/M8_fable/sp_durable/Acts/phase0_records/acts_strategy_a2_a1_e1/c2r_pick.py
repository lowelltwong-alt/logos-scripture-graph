"""Print C2 Stage A seam entries whose any string value mentions one of the given refs (exact path, read only)."""
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")
P = (r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Acts"
     r"\strategy_candidate\checks\c2_independent_reading.json")
d = json.loads(open(P, "rb").read().decode("utf-8"))
print("seam0 keys:", list(d["seams"][0].keys()))
print("hard_places0 keys:", list(d["hard_places"][0].keys()) if d["hard_places"] else None)
want = sys.argv[1:]
for s in d["seams"]:
    key = str(s.get("seam") or s.get("at") or s.get("ref") or "")
    if any(key == w or key.endswith("/" + w) or key.startswith(w + "/") for w in want):
        print(json.dumps(s, ensure_ascii=False)[:900])
