import json
from pathlib import Path
S = Path(__file__).resolve().parent; d = json.loads((S.parent / "rev_r/lane_L2_W2/lens_L2_W2.json").read_text(encoding="utf-8")); k = 0
for rr in d["rows_checked"]:
    for x in rr["layer_recheck"]:
        for l in x["layer_rows"]:
            if l["field"].startswith("parse_code = V-AAM-2S") and not k: l["field"] = l["field"].replace("Aorist", "Present"); k = 1
            elif l["field"].startswith("parse_code = P-2DP") and k == 1: l["field"] = l["field"].replace("P-2DP", "P-1DP"); k = 2
(S / "mut2.json").write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8", newline="\n"); print("planted", k)
