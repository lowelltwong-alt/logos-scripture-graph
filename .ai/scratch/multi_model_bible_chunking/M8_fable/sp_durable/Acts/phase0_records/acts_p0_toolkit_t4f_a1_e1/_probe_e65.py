"""Probe (read-only, mirror + pinned Rom ngram7): E-65 sites, attribution lines, Rom/Acts ngram7 diff."""
import difflib, json, sys
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

OUT = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T4F")
BK = OUT / "mirror" / "M8" / "sp_durable" / "Acts"
ROM_NG = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom\tools\ngram7.py")
sys.path.insert(0, str(BK / "tools"))
sys.dont_write_bytecode = True
spec = spec_from_file_location("sc", BK / "tools" / "_toolkit_selfcheck.py")
sc = module_from_spec(spec)
spec.loader.exec_module(sc)

own = set()
for n in sc.TOP_JSON:
    sc._ints(sc._j(BK / n), own)

TARGETS = {"tools/citation_sweep.py": (100, 120), "tools/_adapt_tools_acts_spec_t1.py": None,
           "tools/_test_marks_tools_acts.py": (208, 211), "tools/_adapt_tools_acts.py": (22, 25),
           "tools/_adapt_tools_acts_spec_t3.py": (204, 207), "tools/_test_ngram7_mask.py": None,
           "tools/_adapt_tools_acts_spec_ngm.py": None}
for rel, rng in TARGETS.items():
    p = BK / rel
    lines = p.read_text(encoding="utf-8").split("\n")
    if rng:
        for i in range(rng[0], rng[1] + 1):
            print("%s:%d: %s" % (p.name, i, lines[i - 1][:230]))
    cands = {}
    for v in sc._consts(p):
        for x in sc.NUM.findall(v):
            k = int(x.replace(",", ""))
            if k >= 100 and k not in own:
                i = v.find(x)
                cands.setdefault(x, v[max(0, i - 40):i + len(x) + 25].replace("\n", "\\n"))
    print("CANDS", p.name, json.dumps(cands, ensure_ascii=False)[:1500])
    print("EXEMPT_NOW", p.name, [e[1] for e in sc.E65_EXEMPT if e[0] == p.name])

dev = sc._j(BK / "acts_device_inventory.json")
a = dev["attribution"]
print("ATTR keys", sorted(a), "len greek", len(a["greek"]), "len english", len(a["english"]),
      "greek_longer", len(a["greek"]) > len(a["english"]))

acts_ng = (BK / "tools" / "ngram7.py").read_text(encoding="utf-8").split("\n")
rom_ng = ROM_NG.read_text(encoding="utf-8").split("\n")
d = [l for l in difflib.unified_diff(rom_ng, acts_ng, "rom", "acts", n=0, lineterm="") if l[:1] in "+-@"]
print("NGRAM7 DIFF lines", len(d))
for l in d[:60]:
    print(l[:200])
