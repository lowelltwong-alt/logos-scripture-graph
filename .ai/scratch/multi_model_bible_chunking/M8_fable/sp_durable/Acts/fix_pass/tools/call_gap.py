"""Account for the gap between a run record's tool_use blocks and the lane's reported tool count. Prints: blocks, unique tool_use ids, duplicate ids,
results, tools by name, and the calls a lane may not count (ToolSearch, harness reads of saved output). Writes the full list to OUT.json (create-only).
usage: call_gap.py AGENT_RECORD.jsonl REPORTED OUT.json"""
import collections, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
recs = [json.loads(l) for l in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines() if l.strip()]; reported = int(sys.argv[2])
uses, ids, results, msgids = [], collections.Counter(), set(), collections.Counter()
for m in recs:
    msg = m.get("message") or {}; c = msg.get("content")
    for b in c if isinstance(c, list) else []:
        if b.get("type") == "tool_use":
            ids[b["id"]] += 1; p = b.get("input") or {}
            uses.append({"id": b["id"], "tool": b["name"], "msg_id": msg.get("id"), "what": (p.get("command") or p.get("file_path") or p.get("pattern") or p.get("query") or p.get("description") or "")[:140]})
        if b.get("type") == "tool_result": results.add(b.get("tool_use_id"))
uniq = {u["id"]: u for u in uses}; by = collections.Counter(u["tool"] for u in uniq.values())
out = {"record": sys.argv[1], "tool_use_blocks": len(uses), "unique_tool_use_ids": len(uniq), "duplicate_ids": {k: v for k, v in ids.items() if v > 1},
       "tool_results": len(results), "uses_without_result": [i for i in uniq if i not in results], "reported_by_lane": reported, "gap_unique_minus_reported": len(uniq) - reported,
       "by_tool": dict(by), "calls": list(uniq.values())}
with open(sys.argv[3], "x", encoding="utf-8", newline="\n") as fh: fh.write(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
print(json.dumps({k: out[k] for k in ("tool_use_blocks", "unique_tool_use_ids", "tool_results", "reported_by_lane", "gap_unique_minus_reported", "by_tool")}, ensure_ascii=False))
print("duplicate ids", len(out["duplicate_ids"]), "uses without result", len(out["uses_without_result"]))
