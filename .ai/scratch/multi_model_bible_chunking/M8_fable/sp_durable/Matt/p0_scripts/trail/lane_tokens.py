"""LANE=TOKENS for each lean reader lane: its agent id from the receipts' landing rows, its real use from usage.py on its own transcript. usage: lane_tokens.py REC P USAGE.py LANE..."""
import json, re, subprocess, sys
rec, P, U, lanes = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]; ids = {}
for l in open(rec, encoding="utf-8"):
    s = l.strip()
    if not s: continue
    try: x = json.loads(s)
    except ValueError: continue
    if x.get("record_kind") == "completion" and str(x.get("lane", "")).startswith("TRAILREAD_K") and x["lane"][10:] in lanes: ids[x["lane"][10:]] = x.get("agent_id")
out = []
for k in lanes:
    assert ids.get(k), ("no landing row with an agent id", k)
    u = subprocess.run([sys.executable, U, "%s=%s/agent-%s.jsonl" % (k, P, ids[k])], capture_output=True, text=True, encoding="utf-8").stdout
    out.append("%s=%s" % (k, re.search(r"\| all (\d+)", u).group(1)))
print(" ".join(out))
