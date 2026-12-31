"""Check a corrections delta against corrections.v13 and the record: each 'was' is exactly one correction's 'new' for that decision and field; every quoted stretch of the new words that is not in 'was' is found in the source files given.
usage: check_delta.py CORR_V13 DELTA PHRASES_FILE SRC... (PHRASES_FILE: one phrase per line that must be found byte for byte in some SRC)"""
import json, sys
sys.stdout.reconfigure(encoding="utf-8"); C = json.load(open(sys.argv[1], encoding="utf-8"))["corrections"]; D = json.load(open(sys.argv[2], encoding="utf-8"))
src = "\n".join(open(f, encoding="utf-8").read() for f in sys.argv[4:]); bad = 0
for d in D:
    m = [c for c in C if c["decision"] == d["decision"] and c["field"] == d["field"] and c["new"] == d["was"]]
    print(d["item"], "matches", len(m)); bad += len(m) != 1
for p in open(sys.argv[3], encoding="utf-8").read().split("\n"):
    if p.strip(): f = p in src; print("FOUND" if f else "MISSING", "|", p); bad += not f
print("BAD", bad)
