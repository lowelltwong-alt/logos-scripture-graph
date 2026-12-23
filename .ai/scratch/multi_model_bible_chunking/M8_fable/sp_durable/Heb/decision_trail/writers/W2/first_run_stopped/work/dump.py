"""W2 lane: print witnesses and marks for a verse window (read-only). Usage: dump.py C.V C.V"""
import importlib.util, json, sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
SPH = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb")
spec = importlib.util.spec_from_file_location("heb_lib", SPH / "tools" / "heb_lib.py")
H = importlib.util.module_from_spec(spec); spec.loader.exec_module(H)
w = H.load_witnesses()
pm = H.load_pmarks()
order = [(c, v) for c in sorted(H.LAST_VERSE) for v in range(1, H.LAST_VERSE[c] + 1)]
def cv(s): c, v = s.split("."); return int(c), int(v)
a, b = cv(sys.argv[1]), cv(sys.argv[2])
win = order[order.index(a):order.index(b) + 1]
def refset(key):
    x = pm.get(key)
    if isinstance(x, dict):
        x = list(x.keys())
    out = set()
    for r in x or []:
        if isinstance(r, str) and r.startswith("Heb."):
            p = r.split(".")
            out.add((int(p[1]), int(p[2])))
        elif isinstance(r, dict):
            rr = r.get("ref") or r.get("verse")
            if rr:
                p = rr.split("."); out.add((int(p[1]), int(p[2])))
    return out
if len(sys.argv) > 3 and sys.argv[3] == "--keys":
    print({k: (type(v).__name__, (len(v) if hasattr(v, "__len__") else v)) for k, v in pm.items()})
    for k, v in pm.items():
        if isinstance(v, list) and v:
            print(k, "first:", json.dumps(v[0], ensure_ascii=False)[:200])
        elif isinstance(v, dict):
            print(k, "keys:", list(v)[:8])
    sys.exit(0)
sets = {k: refset(k) for k in ("rp_paragraph_starts", "web_paragraph_starts", "sbl_variant_sites", "rp_sbl_differences", "web_footnote_verses")}
for x in win:
    marks = [k for k, s in sets.items() if x in s]
    print("== %d:%d marks=%s" % (x + (",".join(marks),)))
    print("RP : " + w["rp"][x])
    print("SBL: " + w["sbl"].get(x, ""))
    print("WEB: " + w["web"].get(x, ""))
