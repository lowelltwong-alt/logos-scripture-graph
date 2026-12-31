"""Witness slices needed for fixtures (word-indexed) + Romans inventory key set. Small output."""
import json, sys
MIR = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T2\mirror\M8\sp_durable"
sys.path.insert(0, MIR + r"\Acts\tools")
import acts_lib
w = acts_lib.load_witnesses()
for face, c, v in (("web", 2, 3), ("web", 28, 31), ("web", 9, 19), ("rp", 1, 1), ("sbl", 1, 1), ("rp", 24, 7),
                   ("rp", 19, 41), ("sbl", 19, 40), ("rp", 28, 29), ("sbl", 15, 18), ("web", 24, 6)):
    t = w[face].get((c, v))
    print(face, "%d:%d" % (c, v), None if t is None else list(enumerate(t.split(" ")))[:14], "len", None if t is None else len(t.split(" ")))
raw = open(MIR + r"\Acts\Acts_web_clean.txt", encoding="utf-8").read().split("\n")
print("raw466", repr(raw[465]))
inv = json.load(open(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\rom_device_inventory.json", encoding="utf-8"))
print("rom_inv top keys", list(inv.keys()))
f = inv.get("formulae")
print("formulae type", type(f).__name__, (list(f.keys())[:12] if isinstance(f, dict) else None))
for k, val in inv.items():
    print(" ", k, type(val).__name__, (len(val) if hasattr(val, "__len__") else val))
print("LAST", {c: acts_lib.LAST_VERSE[c] for c in (1, 2, 8, 10, 15, 24, 28)}, "COUNT", {c: acts_lib.VERSE_COUNT[c] for c in (8, 15, 24)})
pm = acts_lib.load_pmarks()
print("rp_mid", str(pm.get("rp_paragraph_midverse"))[:200])
