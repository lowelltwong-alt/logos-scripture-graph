from pathlib import Path
p = Path(__file__).resolve().parent / "fake_reader.py"; t = p.read_text(encoding="utf-8"); old = '"open_end_rulings": [], "end_review"'
if t.count(old) != 1: raise SystemExit("REFUSED: %d" % t.count(old))
t = t.replace(old, '"open_end_rulings": [{"span": x, "ruling": "accept", "reason": "made up"} for x in man["open_ends"]] if p["n"] == 2 else [], "end_review"')
old2 = "and sends one question on."
if t.count(old2) != 1: raise SystemExit("REFUSED doc")
p.write_bytes(t.replace(old2, "sends one question on, and rules on the open sentence end of packet 2.").encode("utf-8")); print("ok")
