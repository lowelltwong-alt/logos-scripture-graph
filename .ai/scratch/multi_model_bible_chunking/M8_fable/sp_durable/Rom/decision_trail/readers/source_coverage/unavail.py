import hashlib, json, re
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); T = Path(r"C:\Users\lowel\.claude\projects\C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View\8630de85-4b08-4408-acf2-ccbe763580e7\subagents")
sq = lambda s: re.sub(r"\s+", " ", s).strip(); sha = lambda b: hashlib.sha256(b).hexdigest(); d = json.load(open("rom_src_cover.json", encoding="utf-8")); AG = {"DTR": "acd873492e082d7d0", "DTR2": "a54014f236e67c475"}
cands = [p for p in SP.joinpath("Rom").rglob("*") if p.is_file() and ("version_read" in str(p) or ".pre_" in p.name) and p.stat().st_size < 30_000_000]
res = {}
for lane in AG:
    pins = {m[1].replace("\\", "/"): m[2] for m in re.finditer(r"\| `SP\\([^`]+)` \| `([0-9a-f]{64})` \|", (SP / ("Rom/review/BRIEF_%s.md" % lane)).read_text(encoding="utf-8"))}
    recs = [json.loads(l) for l in (T / ("agent-%s.jsonl" % AG[lane])).read_text(encoding="utf-8").splitlines() if l.strip()]; uses, results = {}, []
    for m in recs:
        c = (m.get("message") or {}).get("content")
        for b in c if isinstance(c, list) else []:
            if b.get("type") == "tool_use": p = b["input"]; uses[b["id"]] = p.get("command") or p.get("file_path") or p.get("pattern") or ""
            if b.get("type") == "tool_result":
                q = b.get("content"); q = q if isinstance(q, str) else "\n".join(x.get("text", "") for x in q or [] if isinstance(x, dict)); results.append((uses.get(b.get("tool_use_id"), ""), sq(re.sub(r"(?m)^ *\d+[\t\u2192]", "", q))))
    ALL = "\n".join(t for _, t in results)
    for rel in d[lane]["unavailable"]:
        h = pins[rel]; hit = [c for c in cands if c.name.startswith(rel.split("/")[-1]) and sha(c.read_bytes()) == h]
        if not hit: res[lane + ":" + rel] = "STILL UNAVAILABLE at " + h[:12]; continue
        t = hit[0].read_text(encoding="utf-8"); P = [x[i:i + 80] for l in t.splitlines() if sq(l) for x in [sq(l)] for i in range(0, len(x), 80)]; name = rel.split("/")[-1]
        NAMED = "\n".join(t2 for u, t2 in results if name in u)
        res[lane + ":" + rel] = {"copy": str(hit[0].relative_to(SP)), "pieces": len(P), "shown_anywhere_pct": round(100 * sum(p in ALL for p in P) / len(P), 2), "shown_by_calls_naming_it_pct": round(100 * sum(p in NAMED for p in P) / len(P), 2)}
json.dump(res, open("unavailable_measured.json", "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1); print(json.dumps(res, ensure_ascii=False, indent=0)[:1500])
