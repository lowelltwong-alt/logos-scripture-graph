"""Was record checker K3 shown every packet whole, one before the next, and nothing it may not open? Read from the run's own record, never from what the checker says.
shares: every 80-character piece of each packet must have come back from the Read tool or another tool (99%). order: dec_PNN.json must have been saved after its packet was read whole and before the next one was opened.
usage: reading_check_KC1.py RECORD.jsonl LANE_FOLDER MAP.json CONTRACT OUT.json | --selftest LANE_FOLDER MAP.json CONTRACT"""
import json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sq = lambda s: re.sub(r"[\s\\]+", "", s)
def pieces(t): x = sq(t); return [x[i:i + 80] for i in range(0, len(x), 80)]
def check(rec, L, MP, C):
    L = Path(L).resolve()  # a relative lane folder once made every input look like another path (2026-12-21)
    I, O = L / "in", L / "out"; M = json.loads(MP.read_bytes()); F = sorted(M["files"]); T = {f: (I / f).read_text(encoding="utf-8") for f in F}; back, asked, order = [], [], []; end = {f: sq(T[f])[-120:] for f in F}
    for l in rec.split("\n"):
        try: m = json.loads(l)
        except ValueError: continue
        c = (m.get("message") or {}).get("content")
        for b in c if isinstance(c, list) else []:
            if b.get("type") == "tool_use":
                p = b["input"]; s = " ".join(str(p[k]) for k in ("file_path", "command", "path", "pattern", "url", "query", "script") if k in p); asked.append((b["name"], s, str(p.get("content", ""))))
                for n in re.findall(r"dec_P\d\d\.json", s): order.append(("saved", n)) if b["name"] == "Write" or re.search(r">|write|dump", s) else None
            if b.get("type") == "tool_result":
                q = b.get("content"); q = q if isinstance(q, str) else "\n".join(x.get("text", "") for x in q or [] if isinstance(x, dict)); q = sq(re.sub(r"(?m)^ *\d+[\t\u2192]", "", q)); back.append(q)
                for f in F:
                    if end[f] in q: order.append(("read", f))
    B = "\n".join(back); share = {f: round(100 * sum(p in B for p in pieces(T[f])) / len(pieces(T[f])), 1) for f in F}; LG = C.parents[2] / "ERROR_PATTERN_LEDGER.v1.md"; ok = [str(L), str(C), str(LG)]; norm = lambda s: re.sub(r"[\\/]+", "/", s).lower(); out = []
    for n, s, _ in asked:
        if n in ("Glob", "Grep", "WebFetch", "WebSearch", "Agent", "Task"): out.append("%s: %s" % (n, s[:120]))
        for p in re.findall(r"[a-z]:/[^\s'\"`;|<>)]+", re.sub(r"(?<![a-z0-9])/([a-z])/", r"\1:/", norm(s))):
            if not any(p.startswith(norm(x)) or norm(x).startswith(p.rstrip("/")) for x in ok): out.append(p[:160])
    first, bad, P = {}, [], [f for f in F if f[0] == "P"]
    for i, e in enumerate(order): first.setdefault(e, i)
    for a, f in enumerate(P):
        r, s = first.get(("read", f)), first.get(("saved", "dec_" + f.replace(".md", ".json"))); nx = first.get(("read", P[a + 1])) if a + 1 < len(P) else None
        if r is None or s is None or s < r: bad.append(f + ": no judgment saved after it was read")
        elif nx is not None and nx < s: bad.append(f + ": the next packet was opened before its judgment was saved")
    low = {f: v for f, v in share.items() if v < 99}; o = {"shares_below_99": low, "lowest": min(share.values()), "shares": share, "decisions_in_packets_not_whole": [d for f in low for d in M["files"][f].get("decisions", [])], "other_paths_asked_for": sorted(set(out)), "order": bad, "tool_calls": len(asked), "ledger_opened": [(n, s[:200]) for n, s, _ in asked if LG.name in s], "searches": sum("search.py" in s for _, s, _ in asked)}; o["holds"] = not low and not out and not bad; return o
if sys.argv[1] != "--selftest":
    o = check(Path(sys.argv[1]).read_text(encoding="utf-8"), *(Path(x) for x in sys.argv[2:5])); Path(sys.argv[5]).write_bytes((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(json.dumps({k: v for k, v in o.items() if k != "shares"}, ensure_ascii=False)); sys.exit(not o["holds"])
L, MP, C = (Path(x) for x in sys.argv[2:5]); F = sorted(json.loads(MP.read_bytes())["files"]); F = [f for f in F if f[0] == "P"] + [f for f in F if f[0] != "P"]
def rec(cut=None, extra=None, late=None, none=None):
    E, i = [], 0
    def call(name, inp, res): nonlocal i; i += 1; E.extend([{"message": {"content": [{"type": "tool_use", "id": str(i), "name": name, "input": inp}]}}, {"message": {"content": [{"type": "tool_result", "tool_use_id": str(i), "content": res}]}}])
    hold = []
    for f in F:
        t = (L / "in" / f).read_text(encoding="utf-8"); t = t[:int(len(t) * .9)] if f == cut else t; call("Read", {"file_path": str(L / "in" / f)}, "\n".join("%6d\t%s" % (n, x) for n, x in enumerate(t.split("\n"), 1)))
        [call(*h) for h in hold]; hold = []; w = ("Write", {"file_path": str(L / "out" / ("dec_" + f.replace(".md", ".json"))), "content": "[]"}, "ok")
        if f[0] == "P" and f != none: hold.append(w) if f == late else call(*w)
    if extra: call(*extra)
    return "\n".join(json.dumps(e) for e in E)
g = lambda **k: check(rec(**k), L, MP, C); t = {"a whole reading holds": g()["holds"], "a packet cut short is found": list(g(cut="P01.md")["shares_below_99"]) == ["P01.md"], "a judgment saved late is found": bool(g(late="P02.md")["order"]), "a missing judgment is found": bool(g(none="P03.md")["order"]), "another file is found": bool(g(extra=("Read", {"file_path": str(C.parent.parent / "Heb/NOTES.md")}, "x"))["other_paths_asked_for"]), "a glob is found": bool(g(extra=("Glob", {"pattern": "**/*.json"}, "x"))["other_paths_asked_for"])}
import os; t["a relative lane folder holds"] = check(rec(), Path(os.path.relpath(Path(L).resolve())), MP, C)["holds"]
print(t); sys.exit(not all(t.values()))
