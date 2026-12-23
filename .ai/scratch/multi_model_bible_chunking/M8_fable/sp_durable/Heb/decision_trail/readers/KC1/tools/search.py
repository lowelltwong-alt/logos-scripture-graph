"""Search every string in every field of every record given to you. usage: search.py REGEX [NAME ...]   names: rows RF RS C1 C2 C3 B1 B1map requests labels wordlayer disputes readable notes rp sbl web
It prints where each match stands and the words round it, at most 60 lines, and the full number of matches. It selects and prints; it judges nothing."""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); H = Path(__file__).resolve().parent / "records"
F = {"rows": "Heb_rows.v3.jsonl", "RF": "review_RF.json", "RS": "review_RS.json", "C1": "confirm_C1.json", "C2": "confirm_C2.json", "C3": "confirm_C3.json", "B1": "division_B1.json", "B1map": "verse_numbers_B1.v1.json", "requests": "request_origin.v3.json", "labels": "label_corrections.v2.json", "wordlayer": "words_layer_extract.jsonl", "disputes": "disputes.json", "readable": "DISPUTES_Heb.md", "notes": "NOTES.md", "rp": "Heb_rp.txt", "sbl": "Heb_sbl.txt", "web": "Heb_web_clean.txt"}
def walk(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from walk(v, p + "." + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, p + "[%s]" % (v.get("decision_id", i) if isinstance(v, dict) else i))
    elif o is not None: yield p, str(o)
if len(sys.argv) < 2: raise SystemExit(__doc__)
rx = re.compile(sys.argv[1]); n = 0
for f in sys.argv[2:] or F:
    t = (H / F[f]).read_text(encoding="utf-8"); src = [("line %d" % i, l) for i, l in enumerate(t.split("\n"), 1)] if F[f].endswith((".md", ".txt")) else walk([json.loads(l) for l in t.split("\n") if l]) if F[f].endswith(".jsonl") else walk(json.loads(t))
    for p, s in src:
        for m in rx.finditer(s):
            n += 1
            if n <= 60: print("%s %s | ...%s..." % (f, p, s[max(0, m.start() - 70):m.end() + 90].replace("\n", " ")))
print("MATCHES", n, "" if n <= 60 else "(60 shown: search a narrower pattern or one file)")
