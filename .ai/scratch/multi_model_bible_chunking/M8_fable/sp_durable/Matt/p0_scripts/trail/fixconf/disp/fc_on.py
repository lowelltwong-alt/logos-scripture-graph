"""FC items on given decisions: id, where, verdict, why head. usage: fc_on.py SP_MATT W DEC..."""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); B = Path(sys.argv[1]); w = int(sys.argv[2]); IT = json.load(open(B / "decision_trail/readers/fixconf/packets.v1/items.json", encoding="utf-8")); V = {}
for f in sorted((B / "decision_trail/readers/FC").glob("s*/fc_verdicts_FC_s*.json")):
    D = json.load(open(f, encoding="utf-8")); [V.__setitem__(v["id"], v) for v in (D.get("verdicts") or D.get("items") or D)]
for x in IT:
    if x["decision"] in sys.argv[3:]: v = V[x["id"]]; print(x["id"], x["decision"], x["where"][:50], "|", v["verdict"], "|", (v.get("why") or "")[:w])
