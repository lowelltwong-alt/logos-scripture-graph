"""For the probe's rows whose brief or launch message is missing or differs, search every file under the given roots for the recorded digest.
Prints one line per needed file: run, kind, recorded digest (12), and every path whose bytes match (or NONE). Also prints the recorded path.
usage: find_by_digest.py PROBE.json ROOT ..."""
import hashlib, json, os, sys
sys.stdout.reconfigure(encoding="utf-8")
P = json.load(open(sys.argv[1], encoding="utf-8")); roots = sys.argv[2:]
need = {}
for o in P:
    rows = [json.loads(l) for l in open(o["file"], encoding="utf-8") if l.strip()]
    r = [x for x in rows if x.get("record_kind") == "launch" and x["execution_id"] == o["run"]][0]
    for k, sk in (("brief", "brief_sha256"), ("launch_message", "launch_message_sha256")):
        if o[k] != "ok": need.setdefault(r[sk], []).append((o["run"], k, r[k]))
have = {}
for root in roots:
    for dp, dn, fn in os.walk(root):
        for n in fn:
            p = os.path.join(dp, n)
            try:
                if os.path.getsize(p) > 2_000_000: continue
                h = hashlib.sha256(open(p, "rb").read()).hexdigest()
            except OSError: continue
            if h in need: have.setdefault(h, []).append(p.replace("\\", "/"))
for h, uses in need.items():
    for run, k, rec in uses:
        print(run, k, h[:12], "| recorded:", str(rec)[-70:], "| found:", have.get(h, ["NONE"]))
