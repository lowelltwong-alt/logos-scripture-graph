"""Plan v3 with one share added, K69 = decision 113 alone (the orchestrating session's answer (b), 2026-12-22: after the viewer fix, one fresh reader reads 113, all seven parts, and
its grade stands for 113). Every other share is kept byte for byte (checked). usage: add_k69.py PLAN_V3.json SIZES.json OUT.json (create-only)"""
import json, sys
p = json.load(open(sys.argv[1], encoding="utf-8")); S = json.load(open(sys.argv[2], encoding="utf-8"))["per"]; before = json.dumps(p["shares"], ensure_ascii=False)
assert not any(x["lane"] == "K69" for x in p["shares"]) and any("M8-Matt-113" in x["decisions"] for x in p["shares"] if x["lane"] == "K57")
p["shares"].append({"lane": "K69", "decisions": ["M8-Matt-113"], "n": 1, "chars": S["113"]["chars"], "lines": S["113"]["lines"],
                    "why": "re-read of 113 alone after the viewer fix: rc_view.v3.py's text part had failed on it (SBLGNT has no 17:21), so K57's measure of that part was against cut output; this reader's grade stands for 113 (the orchestrating session's answer (b))"})
assert json.dumps(p["shares"][:-1], ensure_ascii=False) == before
open(sys.argv[3], "x", encoding="utf-8", newline="\n").write(json.dumps(p, ensure_ascii=False, indent=1) + "\n"); print("ok", len(p["shares"]))
