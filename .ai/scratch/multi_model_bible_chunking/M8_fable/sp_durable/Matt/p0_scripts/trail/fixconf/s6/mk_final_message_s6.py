"""final_message_FC_s6.json: the reader's hand-back message, taken from its own transcript. usage: mk_final_message_s6.py TRANSCRIPT OUT"""
import json, sys
m = [c["input"]["message"] for l in open(sys.argv[1], encoding="utf-8") if l.strip() for o in [json.loads(l)] if o.get("type") == "assistant" for c in o["message"]["content"] if c.get("type") == "tool_use" and c["name"] == "SubagentHandback"]
assert len(m) == 1
d = json.loads(m[0]); open(sys.argv[2], "x", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n"); print(d["counts"], d["false"])
