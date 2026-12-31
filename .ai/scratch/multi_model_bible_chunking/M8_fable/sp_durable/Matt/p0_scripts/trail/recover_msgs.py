"""Launch messages that stood in a temporary folder: taken from the opening of the agent's own record and kept only if the digest is the one the launch row recorded.
usage: recover_msgs.py SP RECORDS OUTDIR"""
import hashlib, json, sys
from pathlib import Path
B, P, O = Path(sys.argv[1]) / "Matt", Path(sys.argv[2]), Path(sys.argv[3]); O.mkdir(parents=True, exist_ok=True); h = lambda b: hashlib.sha256(b).hexdigest(); n = 0
for f in ("phase0", "writer", "review"):
    for r in map(json.loads, filter(str.strip, (B / ("matt_%s_attempt_receipts.jsonl" % f)).read_text(encoding="utf-8").splitlines())):
        if r["record_kind"] != "launch" or "sp_durable" in r["launch_message"]: continue
        m = Path(r["launch_message"]); want = r["launch_message_sha256"]; src = None
        if m.exists() and h(m.read_bytes()) == want: b, src = m.read_bytes(), "the file"
        else:
            p = P / ("agent-%s.jsonl" % r["agent_id"])
            if not p.exists(): print(r["execution_id"], "NO RECORD"); continue
            for l in p.read_text(encoding="utf-8").splitlines():
                g = json.loads(l).get("message") or {}
                if g.get("role") == "user":
                    c = g["content"]; t = c if isinstance(c, str) else "".join(x.get("text", "") for x in c if isinstance(x, dict)); break
            for v in (t, t + "\n", t.rstrip() + "\n", t.rstrip()):
                if h(v.encode("utf-8")) == want: b, src = v.encode("utf-8"), "the agent's own record"; break
        if not src: print(r["execution_id"], "DIGEST DIFFERS", len(t)); continue
        q = O / m.name; q.write_bytes(b) if not q.exists() else None; n += h(q.read_bytes()) == want; print(r["execution_id"], "ok from", src)
print(n, "messages at their recorded digest")
