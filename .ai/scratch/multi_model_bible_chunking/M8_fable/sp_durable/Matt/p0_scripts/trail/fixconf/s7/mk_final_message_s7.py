"""final_message_FC_s7.json (the reader's hand-back message, taken from its own transcript) and fc_verdicts_FC_s7.json (the same object: in this sitting the final message was the verdict file, and no other was asked for).
usage: mk_final_message_s7.py TRANSCRIPT OUTDIR"""
import json, sys
m = [c["input"]["message"] for l in open(sys.argv[1], encoding="utf-8") if l.strip() for o in [json.loads(l)] if o.get("type") == "assistant" for c in o["message"]["content"] if c.get("type") == "tool_use" and c["name"] == "SubagentHandback"]
assert len(m) == 1
d = json.loads(m[0])
for n in ("final_message_FC_s7.json", "fc_verdicts_FC_s7.json"): open(sys.argv[2] + "/" + n, "x", encoding="utf-8", newline="\n").write(json.dumps(d, ensure_ascii=False, indent=1) + "\n")
print([(i["id"], i["verdict"]) for i in d["items"]], d["verdict"])
