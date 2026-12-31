"""Step 6: `parsed` prints each edition's own parsing, the two editions' words of a verse side by side."""
from pathlib import Path
p = Path(__file__).resolve().parent / "word_lookup.py"; t = p.read_text(encoding="utf-8")
old = '''        for r in got: print("%s %s word %d %s | %s" % (r["ref"].replace("Matt.", "").replace(".", ":"), r["witness"].upper(), r["index"], r["token"], json.dumps(r["editions_parse_differently"], ensure_ascii=False)))
        print("%d entries. Cite both parsings and choose neither." % len(got)); return 0
'''
new = '''        at = lambda r: tuple(int(x) for x in r["ref"].split(".")[1:]); got.sort(key=lambda r: (at(r), r["witness"] != "rp", r["index"]))
        for r in got: print("%d:%d %s word %d %s | %s | differs in %s" % (*at(r), r["witness"].upper(), r["index"], r["token"], (r.get("parse_decoded") or {}).get("summary") or json.dumps((r.get("parse_decoded") or {}).get("value"), ensure_ascii=False), ", ".join(r["editions_parse_differently"])))
        print("%d words in %d verses. Cite both parsings and choose neither." % (sum(r["witness"] == "rp" for r in got), len({at(r) for r in got}))); return 0
'''
if t.count(old) != 1: raise SystemExit("REFUSED: %d" % t.count(old))
p.write_bytes(t.replace(old, new).encode("utf-8")); print("ok")
