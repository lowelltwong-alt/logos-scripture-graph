"""lean_reading_plan.k75.v1.json: one passage without a dispute, for K75. usage: mk_plan_k75.py SP OUT (create-only)"""
import sys, json, hashlib, subprocess
from pathlib import Path
SP = Path(sys.argv[1]); M = SP / "Matt"; V = M / "p0_scripts/trail/rc_view.v5.py"; d = "M8-Matt-032"; old = json.loads((M / "decision_trail/readers/lean_reading_plan.k74.v1.json").read_text(encoding="utf-8"))
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
n = sum(len(subprocess.run([sys.executable, "-B", str(V), c, d[-3:]], cwd=str(SP), capture_output=True, text=True, encoding="utf-8", check=True).stdout) for c in ("text", "reasons", "readers", "changes", "endreview", "entry", "story"))
doc = json.loads((M / "disputes.json").read_text(encoding="utf-8")); assert d not in {e["decision_id"] for e in doc["entries"]}
out = {"schema": old["schema"], "book": "Matt", "viewer": old["viewer"], "viewer_sha256": sha(V), "disputes_sha256": sha(M / "disputes.json"), "decisions": 1, "chars": n, "cap": old["cap"], "chars_per_decision": {d: n},
       "made_from": "the closing check's rule that a tenth of the passages without a dispute (one of nine) is graded by a reader in force; which of the nine was fixed by a rule before this plan, not by what the passage says", "shares": [{"lane": "K75", "decisions": [d]}]}
open(sys.argv[2], "x", encoding="utf-8", newline="\n").write(json.dumps(out, ensure_ascii=False, indent=1) + "\n"); print(n)
