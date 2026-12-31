"""Romans record readers DTR and DTR2, measured against the SOURCE each was given (its brief's pin table, at the pinned digest), from the run's own tool calls,
as Mark's src_cover.py/src_cover2.py: pieces of 80 characters of each non-empty line, spaces squeezed, Read's line-number prefixes stripped.
Two views per file: (a) shown anywhere in the run's tool results; (b) shown by calls whose input names the file. Every call that cuts, filters or pipes is listed.
usage: rom_src_cover.py OUT.json"""
import hashlib, json, re, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); T = Path(r"C:\Users\lowel\.claude\projects\C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View\8630de85-4b08-4408-acf2-ccbe763580e7\subagents")
sq = lambda s: re.sub(r"\s+", " ", s).strip(); sha = lambda b: hashlib.sha256(b).hexdigest()
AG = {"DTR": "acd873492e082d7d0", "DTR2": "a54014f236e67c475"}
CUT = [(r"\|", "pipe"), (r"\bhead\b", "head"), (r"\btail\b", "tail"), (r"\bgrep\b|\brg\b|Select-String|Where-Object", "grep"), (r"\bjq\b", "jq"), (r"\bcut\b", "cut"), (r"\bsed -n\b", "sed -n"), (r"\bawk\b", "awk"), (r"\bpython", "python")]
def given(lane):
    out = []
    for l in (SP / ("Rom/review/BRIEF_%s.md" % lane)).read_text(encoding="utf-8").splitlines():
        m = re.match(r"\| `SP\\([^`]+)` \| `([0-9a-f]{64})` \|", l)
        if m: out.append((m[1].replace("\\", "/"), m[2]))
    return out
def at(rel, h):
    p = (SP / rel).resolve()
    if p.is_file() and sha(p.read_bytes()) == h: return p.read_bytes(), "the file as it is now"
    q = p.with_name(p.name + ".pre_" + h[:12])
    if q.is_file() and sha(q.read_bytes()) == h: return q.read_bytes(), q.name
    for c in p.parent.glob(p.name + ".pre_*"):
        if sha(c.read_bytes()) == h: return c.read_bytes(), c.name
    return None, "UNAVAILABLE: no copy at the pinned digest"
out = {}
for lane, ag in AG.items():
    recs = [json.loads(l) for l in (T / ("agent-%s.jsonl" % ag)).read_text(encoding="utf-8").splitlines() if l.strip()]; uses, results, calls = {}, [], []
    for m in recs:
        c = (m.get("message") or {}).get("content")
        for b in c if isinstance(c, list) else []:
            if b.get("type") == "tool_use":
                p = b["input"]; s = p.get("command") or p.get("file_path") or p.get("pattern") or ""; how = [n for r, n in CUT if b["name"] in ("Bash", "PowerShell") and re.search(r, s)]
                if b["name"] == "Read" and ("offset" in p or "limit" in p): how.append("Read offset/limit %s/%s" % (p.get("offset"), p.get("limit")))
                uses[b["id"]] = s; calls.append({"tool": b["name"], "cuts": how, "what": s[:160]})
            if b.get("type") == "tool_result":
                q = b.get("content"); q = q if isinstance(q, str) else "\n".join(x.get("text", "") for x in q or [] if isinstance(x, dict)); results.append((uses.get(b.get("tool_use_id"), ""), sq(re.sub(r"(?m)^ *\d+[\t\u2192]", "", q))))
    ALL = "\n".join(t for _, t in results); per = {}
    for rel, h in given(lane):
        b, src = at(rel, h); name = rel.split("/")[-1]
        if b is None: per[rel] = {"source": src}; continue
        t = b.decode("utf-8", "replace"); P = [x[i:i + 80] for l in t.splitlines() if sq(l) for x in [sq(l)] for i in range(0, len(x), 80)]
        if not P: per[rel] = {"source": src, "pieces": 0}; continue
        NAMED = "\n".join(t2 for u, t2 in results if name in u)
        cutting = [c["what"] for c in calls if c["cuts"] and name in c["what"]]
        per[rel] = {"source": src, "pieces": len(P), "shown_anywhere_pct": round(100 * sum(p in ALL for p in P) / len(P), 2), "shown_by_calls_naming_it_pct": round(100 * sum(p in NAMED for p in P) / len(P), 2), "calls_naming_it_that_cut": len(cutting), "examples": cutting[:3]}
    got = {k: v for k, v in per.items() if "pieces" in v and v["pieces"]}
    out[lane] = {"agent_id": ag, "given": len(per), "measured": len(got), "unavailable": [k for k, v in per.items() if "pieces" not in v], "least_shown_anywhere": min((v["shown_anywhere_pct"], k) for k, v in got.items()),
                 "files_under_99_anywhere": sorted((v["shown_anywhere_pct"], k) for k, v in got.items() if v["shown_anywhere_pct"] < 99), "files_under_99_by_naming_calls": sorted((v["shown_by_calls_naming_it_pct"], k) for k, v in got.items() if v["shown_by_calls_naming_it_pct"] < 99),
                 "tool_calls": len(calls), "calls_with_a_cut_filter_or_pipe": sum(1 for c in calls if c["cuts"]), "per_file": per}
Path(sys.argv[1]).write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
for k, v in out.items(): print(k, "given", v["given"], "measured", v["measured"], "unavailable", len(v["unavailable"]), "least", v["least_shown_anywhere"], "under99 anywhere", len(v["files_under_99_anywhere"]), "under99 naming", len(v["files_under_99_by_naming_calls"]), "calls", v["tool_calls"], "cut", v["calls_with_a_cut_filter_or_pipe"])
