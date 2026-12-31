"""where_compact.py RECORD.jsonl : figures only. The record line and time of every compaction mark, beside the lines and times of every file write and assembler run, and the running total of tokens."""
import json, sys
seen, tot = set(), 0
for i, l in enumerate(open(sys.argv[1], encoding="utf-8"), 1):
    r = json.loads(l); m = r.get("message") if isinstance(r.get("message"), dict) else {}; t = str(r.get("timestamp"))[11:23]
    if r.get("subtype") in ("compact_boundary", "microcompact_boundary") or r.get("isCompactSummary"): print(i, t, "COMPACTION", r.get("subtype"), json.dumps({k: v for k, v in (r.get("compactMetadata") or {}).items() if not isinstance(v, (list, dict))})[:300])
    u = m.get("usage")
    if r.get("type") == "assistant" and u and m.get("id") not in seen:
        seen.add(m.get("id")); tot += sum(u.get(k) or 0 for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")); print(i, t, "reply", len(seen), "running total (first block's figures)", tot)
    for c in m.get("content") if r.get("type") == "assistant" and isinstance(m.get("content"), list) else []:
        if c.get("type") == "tool_use" and (c["name"] in ("Write", "SubagentHandback") or "assemble_record_check" in str(c.get("input", {}).get("command")) and "record_check_K33.json" in str(c["input"].get("command"))): print(i, t, c["name"], str(c["input"].get("file_path") or "")[-9:])
