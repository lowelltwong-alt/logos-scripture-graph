"""Collect every script a review or writer lane wrote. Source 1: its folder in rev_r. Source 2: its transcript's Write, Edit and heredoc calls, replayed in order.
No transcript text is printed. usage: replay_scripts.py TD OUTDIR"""
import hashlib, json, re, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); TD, OUT = Path(sys.argv[1]), Path(sys.argv[2]); RR = Path("../rev_r")
sha = lambda b: hashlib.sha256(b).hexdigest(); runs = {}
for f in ("Rev/review/rev_review_attempt_receipts.jsonl", "Rev/rev_writer_attempt_receipts.jsonl"):
    for l in (SP / f).read_text(encoding="utf-8").splitlines():
        r = json.loads(l); m = re.match(r"rev_(review|writer)_(.+)_a(\d+)$", str(r.get("attempt_id")))
        if m and r.get("agent_id"): runs[r["agent_id"]] = (m[1], (m[2] if m[1] == "review" else "W_" + m[2]).upper() + ("" if m[3] == "1" else "_a" + m[3]))
def replay(aid):
    p = TD / ("agent-%s.jsonl" % aid); fs = {}; bad = set()
    if not p.is_file(): return None, bad
    for l in p.open(encoding="utf-8"):
        if '"tool_use"' not in l: continue
        c = (json.loads(l).get("message") or {}).get("content")
        for b in c if isinstance(c, list) else []:
            if b.get("type") != "tool_use": continue
            i = b["input"]; n = i.get("file_path", "").replace("\\", "/").split("/")[-1]
            if b["name"] == "Write" and n.endswith(".py"): fs[n] = i["content"]; bad.discard(n)
            elif b["name"] == "Edit" and n.endswith(".py"):
                if n in fs and (fs[n].count(i["old_string"]) == 1 or i.get("replace_all") and i["old_string"] in fs[n]): fs[n] = fs[n].replace(i["old_string"], i["new_string"])
                else: bad.add(n)
            elif b["name"] in ("Bash", "PowerShell"):
                for m in re.finditer(r"cat\s*>\s*(\S+\.py)\S*\s*<<\s*'?\"?(\w+)'?\"?\n(.*?)\n\2(?:\n|$)", i.get("command", ""), re.S): n = m[1].strip("\"'").split("/")[-1]; fs[n] = m[3] + "\n"; bad.discard(n)
                k = i.get("command", "")
                if re.search(r"write_text|write_bytes|\.replace\(|['\"]w['\"]|\bmv |\bcp |Set-Content|Out-File|tee ", k):       # changed by a command that this replay does not run
                    made = {x.strip("\"'").split("/")[-1] for x in re.findall(r"cat\s*>\s*(\S+\.py)", k)}
                    for x in re.findall(r"([A-Za-z_]\w*\.py)\b", re.sub(r"cat\s*>\s*(\S+\.py)\S*\s*<<\s*'?\"?(\w+)'?\"?\n(.*?)\n\2(?:\n|$)", "", k, flags=re.S)):
                        if x in fs and x not in made: bad.add(x)
                for m in re.finditer(r"sed -i\S*\s.*?(\w+\.py)", i.get("command", "")): bad.add(m[1])
    return fs, bad
cmpd = same = 0; rows = []; nofile = []; big = []; diff = []; CITED = set(json.load(open("scripts_cited.json"))["cited_by"])
for aid, (kind, lane) in sorted(runs.items(), key=lambda x: x[1]):
    fs, bad = replay(aid)
    if fs is None: nofile.append(lane); fs = {}
    disk = {p.name: p.read_bytes() for p in (RR / ("lane_" + lane)).rglob("*.py")} if (RR / ("lane_" + lane)).is_dir() else {}
    for n in sorted(set(fs) | set(disk)):
        a = fs.get(n); a = a.encode("utf-8") if a is not None else None; b = disk.get(n)
        if a is not None and b is not None and n not in bad: cmpd += 1; ok = a.replace(b"\r\n", b"\n") == b.replace(b"\r\n", b"\n"); same += ok; diff += [] if ok else [(lane, n)]
        body = b if b is not None else a; src = "lane folder" if b is not None else "replayed from the run's own Write, Edit and heredoc calls" + (" (an edit could not be replayed: may differ from the last version)" if n in bad else "")
        body = body.replace(b"\r\n", b"\n")
        if len(body) > 60000 and n not in CITED: big.append((lane, n, len(body))); continue
        d = OUT / lane; d.mkdir(parents=True, exist_ok=True); (d / n).write_bytes(body); rows.append({"lane": lane, "file": "%s/%s" % (lane, n), "agent_id": aid, "source": src, "sha256": sha(body), "bytes": len(body)})
(OUT / "MANIFEST.v1.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8", newline="\n")
c = json.load(open("scripts_cited.json")); got = {r["file"].split("/")[1] for r in rows}; print("runs", len(runs), "no transcript", nofile, "| files", len(rows), "KB", sum(r["bytes"] for r in rows) // 1024, "| replay equals the file on disk", same, "of", cmpd, "| uncertain", sum("may differ" in r["source"] for r in rows))
print("cited and still missing:", {n: c["cited_by"][n][:3] for n in c["miss"] if n not in got})
print("left out as large and uncited", len(big), sum(x[2] for x in big) // 1024, "KB | replay differs:", diff[:14])
