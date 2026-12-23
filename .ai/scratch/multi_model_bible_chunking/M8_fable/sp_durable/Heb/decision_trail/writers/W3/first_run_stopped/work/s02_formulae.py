import json, sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
BK = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Heb")
d = json.loads((BK / "heb_device_inventory.json").read_text(encoding="utf-8"))
fe = d["formulae"]
e0 = fe["echontes_oun"]
print("sample verses_rp", e0["verses_rp"][:3], "positions_rp", str(e0["positions_rp"])[:200])
def inr(v):
    if isinstance(v, (list, tuple)) and len(v) == 2 and all(isinstance(n, int) for n in v):
        c, vv = v
    else:
        s = str(v).replace("Heb.", "").replace(".", ":")
        c, vv = (int(n) for n in s.split(":"))
    return (4, 11) <= (c, vv) <= (7, 13)
for name, e in fe.items():
    rv = [v for v in e.get("verses_rp") or [] if inr(v)]
    sv = [v for v in e.get("verses_sbl") or [] if inr(v)]
    if rv or sv:
        print(name, "fam=%s onset=%s" % (e.get("family"), e.get("onset_candidate")), "rp", rv, "sbl", sv,
              "| dis", str(e.get("witness_disagreements"))[:160])
