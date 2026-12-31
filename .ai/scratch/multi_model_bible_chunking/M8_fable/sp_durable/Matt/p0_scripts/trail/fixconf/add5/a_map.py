"""FC A items: id, decision, the FC verdict and its why (cut W), from items.json and the filed FC verdict files. usage: a_map.py SP_MATT W ID..."""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); B = Path(sys.argv[1]); w = int(sys.argv[2]); I = {x["id"]: x for x in json.load(open(B / "decision_trail/readers/fixconf/packets.v1/items.json", encoding="utf-8"))}
V = {}
for f in sorted((B / "decision_trail/readers/FC").glob("s*/fc_verdicts_FC_s*.json")):
    D = json.load(open(f, encoding="utf-8")); L = D.get("verdicts") or D.get("items") or D
    for v in L: V[v["id"]] = (f.parent.name, v)
for i in sys.argv[3:]:
    s, v = V[i]; print(i, I[i]["decision"], s, v.get("verdict"), "|", I[i]["where"][:60], "|", (v.get("why") or "")[:w])
