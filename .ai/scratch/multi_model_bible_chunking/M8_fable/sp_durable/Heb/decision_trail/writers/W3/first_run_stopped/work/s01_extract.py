"""W3 lane: extract the range data (read-only on SP). Prints compact text; writes only into this work dir."""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
BK = SP / "Heb"
import importlib.util
spec = importlib.util.spec_from_file_location("heb_lib", BK / "tools" / "heb_lib.py")
H = importlib.util.module_from_spec(spec)
spec.loader.exec_module(H)

mode = sys.argv[1]
order = [(c, v) for c in sorted(H.LAST_VERSE) for v in range(1, H.LAST_VERSE[c] + 1)]
pos = {x: i for i, x in enumerate(order)}
lo, hi = pos[(4, 11)], pos[(7, 13)]
rng = order[lo:hi + 1]
W = H.load_witnesses()
pm = H.load_pmarks()
k = lambda r: tuple(int(n) for n in r.split(".")[1:])

if mode == "text":
    for x in rng:
        print("%d:%d" % x)
        print(" RP ", W["rp"][x])
        print(" SB ", W["sbl"][x])
        print(" WEB", W["web"][x])
elif mode == "marks":
    inr = lambda lst: ["%d:%d" % k(r) for r in lst if k(r) in set(rng)]
    print("rp_pilcrow", inr(pm["rp_paragraph_starts"]))
    print("web_para", inr(pm["web_paragraph_starts"]))
    print("sbl_signs", inr(pm["sbl_variant_sites"]))
    print("rp_sbl_diff", inr(pm["rp_sbl_differences"]))
    print("web_fn", inr(list(pm["web_footnote_verses"])))
    print("keys", sorted(pm))
elif mode == "dinv":
    d = json.loads((BK / "heb_device_inventory.json").read_text(encoding="utf-8"))
    print("top keys", sorted(d))
    for kk in sorted(d):
        v = d[kk]
        if isinstance(v, dict):
            print(kk, "->", sorted(v)[:40])
elif mode == "plan":
    p = json.loads((BK / "strategy_plan_Heb.json").read_text(encoding="utf-8"))
    print("top keys", sorted(p))
    for pp in p["parents"]:
        if pp["id"] in ("P06", "P07", "P08", "P09", "P10"):
            print(json.dumps(pp, ensure_ascii=False)[:600])
    for pp in p["parts"]:
        if pp["id"] == "W3":
            print(json.dumps(pp, ensure_ascii=False))
    print("cal in range", [v for v in p["cal_no_onset"]["verses_web"] if k("Heb." + v.replace(":", ".")) in set(rng)])

if mode == "fam":
    d = json.loads((BK / "heb_device_inventory.json").read_text(encoding="utf-8"))
    csc = d["citation_sweep_constants"]
    R = set(rng)
    for kk in sorted(csc):
        v = csc[kk]
        if kk.endswith("_PAIRS") and isinstance(v, list):
            hit = ["%d:%d" % tuple(x) for x in v if tuple(x) in R]
            if hit:
                print(kk, hit)
    print("--- formulae with hits in 4:11-7:13")
    fe = d["formulae"]
    ex = next(iter(fe.values()))
    print("entry fields", sorted(ex))
    for name, e in fe.items():
        rv = [r for r in (e.get("rp_verses") or []) if k("Heb." + r.replace(":", ".") if ":" in r else r) in R]
        sv = [r for r in (e.get("sbl_verses") or []) if k("Heb." + r.replace(":", ".") if ":" in r else r) in R]
        if rv or sv:
            print(name, "fam=%s role=%s" % (e.get("family"), e.get("role")), "rp", rv, "sbl", sv)
    print("attribution", json.dumps(d["attribution"], ensure_ascii=False))
