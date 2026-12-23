"""Did the bare-text reader read its files whole, and nothing else? Read from the run's own record, never from what the reader says.
shares: every 80-character piece of RP, SBLGNT and WEB, each on its own, must have come back from a tool (99%). paths: every path the reader asked for must be one of its own, the contract, or the ledger, of which the launch message lets it read two short ranges (each such call is listed). order: the first marks of a file must have been saved after that file was read and before the next one, and division.json after them all.
usage: reading_check_B1.py RECORD.jsonl LANE_FOLDER MAP.json CONTRACT OUT.json | --selftest LANE_FOLDER MAP.json CONTRACT WORK"""
import json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sq = lambda s: re.sub(r"[\s\\]+", "", s)
def check(rec, L, MP, C):
    I, O = L / "in", L / "out"; F = [f["file"] for f in json.loads(MP.read_text(encoding="utf-8"))["files"]]; T = {f: (I / f).read_text(encoding="utf-8") for f in F}; back, asked, order, use = [], [], [], {}
    for l in rec.split("\n"):
        try: m = json.loads(l)
        except ValueError: continue
        c = (m.get("message") or {}).get("content")
        for b in c if isinstance(c, list) else []:
            if b.get("type") == "tool_use":
                p = b["input"]; use[b["id"]] = p; s = " ".join(str(p[k]) for k in ("file_path", "command", "path", "pattern", "content", "url", "query", "script") if k in p and not (k == "content" and "file_path" in p)); asked.append((b["name"], s))
                for n in re.findall(r"(marks_T\d\d\.json|division\.json)", s if b["name"] == "Write" or re.search(r">|write|open|dump", s) else ""): order.append(("saved", n))
            if b.get("type") == "tool_result":
                q = b.get("content"); q = q if isinstance(q, str) else "\n".join(x.get("text", "") for x in q or [] if isinstance(x, dict)); q = sq(re.sub(r"(?m)^ *\d+[\t\u2192]", "", q)); back.append(q)
                for f in F:
                    if sq(T[f][-160:]) in q: order.append(("read", f))
    B = "\n".join(back); share = {}
    for k in ("RP", "SBLGNT", "WEB"):
        P = set()
        for t in T.values():
            for x in re.findall(r"(?m)^%s: (.+)$" % k, t): x = sq(x); P |= {x[i:i + 80] for i in range(0, max(1, len(x)), 80)}
        share[k] = round(100 * sum(p in B for p in P) / len(P), 1)
    LG = C.parents[2] / "ERROR_PATTERN_LEDGER.v1.md"; ok = [str(L), str(C), str(LG)]; norm = lambda s: re.sub(r"[\\/]+", "/", s).lower(); out = []
    for n, s in asked:
        if n in ("Glob", "Grep", "WebFetch", "WebSearch", "Agent", "Task"): out.append("%s: %s" % (n, s[:120]))
        s = re.sub(r"(?<![a-z0-9])/([a-z])/", r"\1:/", norm(s))
        for p in re.findall(r"[a-z]:/[^\s'\"`;|<>)]+", s):
            if not any(p.startswith(norm(x)) or norm(x).startswith(p.rstrip("/")) for x in ok): out.append(p[:160])
    first = {}
    for i, e in enumerate(order): first.setdefault(e, i)
    bad = []
    for a, f in enumerate(F):
        r, s = first.get(("read", f)), first.get(("saved", "marks_" + f.replace(".md", ".json"))); nx = first.get(("read", F[a + 1])) if a + 1 < len(F) else first.get(("saved", "division.json"))
        if r is None or s is None or s < r: bad.append(f + ": no marks saved after it was read")
        elif nx is not None and nx < s: bad.append(f + ": the next step came before its marks were saved")
    if ("saved", "division.json") not in first: bad.append("division.json: not seen being saved")
    o = {"shares": share, "other_paths_asked_for": sorted(set(out)), "order": bad, "tool_calls": len(asked), "ledger_opened": [(n, s[:200]) for n, s in asked if LG.name in s]}; o["holds"] = min(share.values()) >= 99 and not out and not bad; return o
if sys.argv[1] != "--selftest":
    o = check(Path(sys.argv[1]).read_text(encoding="utf-8"), *(Path(x) for x in sys.argv[2:5])); Path(sys.argv[5]).write_bytes((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(json.dumps(o, ensure_ascii=False)); sys.exit(not o["holds"])
L, MP, C = (Path(x) for x in sys.argv[2:5]); F = sorted(p.name for p in (L / "in").glob("T*.md"))
def rec(cut=None, extra=None, swap=False, nomark=None):
    E, i = [], 0
    def call(name, inp, res): nonlocal i; i += 1; E.extend([{"message": {"content": [{"type": "tool_use", "id": str(i), "name": name, "input": inp}]}}, {"message": {"content": [{"type": "tool_result", "tool_use_id": str(i), "content": res}]}}])
    for f in F:
        t = (L / "in" / f).read_text(encoding="utf-8"); t = t[:len(t) // 2] if f == cut else t; w = lambda: call("Write", {"file_path": str(L / "out" / ("marks_" + f.replace(".md", ".json"))), "content": "{}"}, "ok")
        if swap: w()
        call("Read", {"file_path": str(L / "in" / f)}, "\n".join("%6d\t%s" % (n, x) for n, x in enumerate(t.split("\n"), 1)))
        if not swap and f != nomark: w()
    if extra: call(*extra)
    call("Write", {"file_path": str(L / "out/division.json"), "content": "{}"}, "ok"); return "\n".join(json.dumps(e) for e in E)
g = lambda **k: check(rec(**k), L, MP, C); t = {"a whole reading holds": g()["holds"], "half a file is found": min(g(cut=F[2])["shares"].values()) < 99, "marks before reading are found": bool(g(swap=True)["order"]), "missing marks are found": bool(g(nomark=F[1])["order"]), "another file is found": bool(g(extra=("Read", {"file_path": str(C.parent.parent / "Heb/review/Heb_rows.v3.jsonl")}, "x"))["other_paths_asked_for"]), "a bash path is found": bool(g(extra=("Bash", {"command": "cat /c/wt/logos-t423-m8-fable/x.md"}, "x"))["other_paths_asked_for"]), "a glob is found": bool(g(extra=("Glob", {"pattern": "**/*.json"}, "x"))["other_paths_asked_for"])}
print(t); sys.exit(not all(t.values()))
