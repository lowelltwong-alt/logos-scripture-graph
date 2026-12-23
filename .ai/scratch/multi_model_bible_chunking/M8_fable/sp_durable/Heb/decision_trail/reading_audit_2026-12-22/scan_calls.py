"""Every tool call of a reader run, from its own record: what it ran, whether the command piped, filtered or cut what came back, whether a Read was ranged,
and whether the harness cut the result (persisted-output preview or a truncation note). Prints a small summary; writes the full table to OUT.json.
usage: scan_calls.py OUT.json LABEL=RECORD.jsonl [...]"""
import json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
CUT = {"pipe": r"(?<!\|)\|(?!\|)", "head": r"\bhead\b", "tail": r"\btail\b", "cut": r"\bcut\s+-", "grep": r"\b(grep|rg|findstr|Select-String)\b", "sed": r"\bsed\b", "awk": r"\bawk\b",
       "jq": r"\bjq\b", "ps_first": r"Select-Object|-First\b|-Last\b|-TotalCount|-Tail\b", "slice": r"\[\s*-?\d*\s*:\s*-?\d*\s*\]", "redirect": r"(?<![0-9&])>{1,2}\s*[^&\s]"}
TRUNC = r"<persisted-output>|Output too large|\[truncated|characters truncated|output truncated|\.\.\. \(\d+ (more )?(lines|chars)"
def text(c): return c if isinstance(c, str) else "\n".join(x.get("text", "") for x in c or [] if isinstance(x, dict))
out, summ = {}, {}
for a in sys.argv[2:]:
    lab, p = a.split("=", 1); calls, res = {}, {}
    for l in Path(p).read_text(encoding="utf-8").split("\n"):
        try: m = json.loads(l)
        except ValueError: continue
        for b in (m.get("message") or {}).get("content") or [] if isinstance((m.get("message") or {}).get("content"), list) else []:
            if b.get("type") == "tool_use": calls[b["id"]] = {"tool": b["name"], "input": b["input"]}
            elif b.get("type") == "tool_result": res[b["tool_use_id"]] = {"text": text(b.get("content")), "full": m.get("toolUseResult")}
    rows = []
    for i, c in calls.items():
        inp = c["input"]; cmd = str(inp.get("command") or inp.get("script") or ""); r = res.get(i, {}); t = r.get("text", "")
        fl = [k for k, rx in CUT.items() if cmd and re.search(rx, re.sub(r"<<'?EOF'?.*?\nEOF", "", cmd, flags=re.S))]
        full = r.get("full"); fs = full.get("stdout") if isinstance(full, dict) else None
        rows.append({"tool": c["tool"], "cmd": cmd[:400], "file_path": inp.get("file_path"), "ranged_read": c["tool"] == "Read" and any(k in inp for k in ("offset", "limit", "pages")),
                     "range": {k: inp[k] for k in ("offset", "limit") if k in inp}, "flags": fl, "harness_cut": bool(re.search(TRUNC, t)), "shown_chars": len(t),
                     "full_stdout_chars": len(fs) if isinstance(fs, str) else None, "heredoc": "<<" in cmd})
    out[lab] = rows; tools = {}
    for r in rows: tools[r["tool"]] = tools.get(r["tool"], 0) + 1
    fc = {}
    for r in rows:
        for f in r["flags"]: fc[f] = fc.get(f, 0) + 1
    summ[lab] = {"calls": len(rows), "tools": tools, "commands_with_flag": fc, "ranged_reads": sum(r["ranged_read"] for r in rows), "harness_cut_results": sum(r["harness_cut"] for r in rows),
                 "shown_shorter_than_stdout": sum(1 for r in rows if r["full_stdout_chars"] and r["shown_chars"] + 50 < r["full_stdout_chars"])}
Path(sys.argv[1]).write_bytes(json.dumps({"summary": summ, "calls": out}, ensure_ascii=False, indent=1).encode())
for k, v in summ.items(): print(k, json.dumps(v, ensure_ascii=False))
