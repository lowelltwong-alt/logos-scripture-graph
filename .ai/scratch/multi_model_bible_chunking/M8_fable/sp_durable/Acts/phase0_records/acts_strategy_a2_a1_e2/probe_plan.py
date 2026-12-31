"""Measure the a1 plan's serialisation format and print its shape (small output)."""
import json, sys
sys.stdout.reconfigure(encoding="utf-8")
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
p = SP + r"\Acts\strategy_candidate\strategy_plan_Acts.a1.json"
raw = open(p, "rb").read()
d = json.loads(raw.decode("utf-8"))
hits = []
for ind in (None, 1, 2, 4):
    for ea in (False, True):
        for nl in ("", "\n"):
            for seps in (None, (",", ": "), (",", ":")):
                try:
                    s = json.dumps(d, indent=ind, ensure_ascii=ea, separators=seps) + nl
                except Exception:
                    continue
                if s.encode("utf-8") == raw:
                    hits.append((ind, ea, repr(nl), seps))
print("FORMAT_HITS", hits)
print("TOP_KEYS", list(d.keys()))
for k, v in d.items():
    if isinstance(v, list):
        print(" ", k, "list", len(v), "first:", json.dumps(v[0], ensure_ascii=False)[:300] if v else None)
    elif isinstance(v, dict):
        print(" ", k, "dict keys", list(v.keys())[:15])
    else:
        print(" ", k, "=", json.dumps(v, ensure_ascii=False)[:200])
print("FFER", json.dumps(d.get("for_fable_end_review"), ensure_ascii=False, indent=0)[:5000])
