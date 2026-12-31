"""Adversarial mirrors for verify_23.py: copies the files it reads from SP/Matt into MIRROR/m1 and MIRROR/m2, then m1 adds "2:8/2:9" to RF/F3/S10.json seams (v3: 24:2/24:3 is already among a blind reader's seams, so it tests nothing);
m2 adds a start at 26:51 to C4/E24.json's passage. usage: mut_23.py SP_MATT MIRROR"""
import json, shutil, sys
from pathlib import Path
S, M = Path(sys.argv[1]), Path(sys.argv[2])
fs = [Path("decision_trail/readers/shown_before.v3.json")] + [p.relative_to(S) for k in ("RS", "RF") for p in (S / "decision_trail/readers" / k).glob("*/S*.json")] + [p.relative_to(S) for c in range(1, 7) for p in (S / "review/r1/confirm" / ("C%d" % c)).glob("E*.json")]
for m in ("m1", "m2"):
    for f in fs: (M / m / f).parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(S / f, M / m / f)
p = M / "m1/decision_trail/readers/RF/F3/S10.json"; d = json.loads(p.read_text(encoding="utf-8")); d["seams"].append("2:8/2:9"); p.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
p = M / "m2/review/r1/confirm/C4/E24.json"; d = json.loads(p.read_text(encoding="utf-8")); d["passages"][0]["starts"].append({"at": "26:51", "sure": "clear", "why": "test"}); p.write_text(json.dumps(d, ensure_ascii=False), encoding="utf-8")
print(len(fs), "files copied to m1 m2; mutations made")
