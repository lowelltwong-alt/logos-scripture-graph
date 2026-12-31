"""Write the manifest of the fix pass's application steps (Acts, 2026-12-22): each step's tool, input, output and their sha256, from the bytes. Create-only.
usage, from sp_durable: seq_manifest.py SEQDIR OUT.json"""
import hashlib, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); Q = Path(sys.argv[1]); h = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
S = "C:/Users/lowel/AppData/Local/Temp/claude/s/390119292798/scratchpad/acts_w"
base = "Acts/fix_pass/trial/rows_after_sign_rewrite.jsonl"
steps = [("apply_fix_acts.py", "FX1 answers (fix_pass/landing/FX1/answers.jsonl), pack_FX1", base, Q / "after_FX1.jsonl"),
         ("apply_fix_acts.py", "FX2 answers (fix_pass/landing/FX2/answers.jsonl), pack_FX2", Q / "after_FX1.jsonl", Q / "after_FX2.jsonl"),
         ("apply_fix_acts.py", "FX3 e2 answers (fix_pass/landing/FX3/e2/answers.jsonl), pack_FX3", Q / "after_FX2.jsonl", Q / "after_FX3.jsonl"),
         ("add_tag_acts.py", "M8-Acts-113 G2705, the coordinating session's ruling of 04:53Z", Q / "after_FX3.jsonl", Q / "after_tag.jsonl"),
         ("retag_quotes_acts.py", "tag pass v2 (citation_sweep binding)", Q / "after_tag.jsonl", Q / "after_retag.jsonl")]
out = {"base": {"path": base, "sha256": h(base)}, "answers_sha256": {k: h(v) for k, v in (("FX1", S + "/lane_FX1/answers.jsonl"), ("FX2", S + "/lane_FX2/answers.jsonl"), ("FX3_e2", S + "/lane_FX3_e2/answers.jsonl"))},
       "steps": [{"tool": "Acts/fix_pass/tools/" + t, "with": w, "in_sha256": h(i), "out": Path(o).name, "out_sha256": h(o)} for t, w, i, o in steps]}
for a, b in zip(out["steps"], out["steps"][1:]): assert a["out_sha256"] == b["in_sha256"], "the chain is broken"
with open(sys.argv[2], "x", encoding="utf-8", newline="\n") as fh: fh.write(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print(json.dumps({"final": out["steps"][-1]["out_sha256"][:12], "steps": len(steps)}))
