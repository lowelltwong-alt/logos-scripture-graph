"""usage: adv_land_ask.py LAND.py TRANSCRIPT PTR ASK REL FACTS ASKED_AT UB UA WORKDIR : damages a copy of a landed transcript in one way at a time; every copy must be refused, the
untouched one taken. Copies go to WORKDIR (new). Nothing else is written."""
import json, re, subprocess, sys
from pathlib import Path
land, tr, ptr, ask, rel, facts, at, ub, ua, wd = sys.argv[1:11]; W = Path(wd); W.mkdir()
base = [json.loads(l) for l in Path(tr).read_text(encoding="utf-8").split("\n") if l.strip()]; cut = at.replace("Z", "")
late = lambda m: str(m.get("timestamp", "")) > cut                                                                                  # noqa: E731
def each(L, kind, f):
    n = 0
    for m in L:
        c = (m.get("message") or {}).get("content")
        if late(m) and isinstance(c, list):
            for b in list(c):
                if isinstance(b, dict) and b.get("type") == kind: n += bool(f(m, c, b))
    assert n, "the damage touched nothing"
def msg(L):
    for m in L:
        if late(m) and m.get("type") == "user":
            s = json.dumps(m, ensure_ascii=False)
            if "how do you grade the reason" in s: m.update(json.loads(s.replace("real, thin or false? Give your reason", "surely real by now? Give your reason"))); return
    raise AssertionError("no message")
def extra(L): each(L, "tool_use", lambda m, c, b: b["name"] == "Read" and (c.append({"type": "tool_use", "id": "x1", "name": "Bash", "input": {"command": "ls"}}) or True))
def other(L): each(L, "tool_use", lambda m, c, b: b["name"] == "Read" and (b["input"].update(file_path="C:/x/ask_other.txt") or True))
def part(L):
    def f(m, c, b):
        t = b.get("content"); s = t if isinstance(t, str) else "".join(x.get("text", "") for x in t)
        if not re.search(r"^\s*1\t", s, re.M): return False
        s = s.split("\n"); b["content"] = "\n".join(s[: len(s) * 2 // 3]); return True
    each(L, "tool_result", f)
def rep(a, z, n=0):
    def g(L): each(L, "tool_use", lambda m, c, b: b["name"] == "SubagentHandback" and re.search(a, b["input"]["message"]) and (b["input"].update(message=re.sub(a, z, b["input"]["message"], count=n)) or True))
    return g
def twice(L): each(L, "tool_use", lambda m, c, b: b["name"] == "SubagentHandback" and (c.append(json.loads(json.dumps(b))) or True))
tests = {"untouched": lambda L: None, "message changed": msg, "a second tool": extra, "another file read": other, "a third not shown": part, "no grade": rep("GRADE:", "MARK:"), "no reason": rep("REASON:", "BECAUSE:"),
         "two grades": rep("GRADE:", "GRADE: thin\nGRADE:", 1), "another decision": rep(r"DECISION: M8-Acts-\d{3}", "DECISION: M8-Acts-001", 1), "one left out": rep(r"(?s)\nDECISION:.*$", ""), "reported twice": twice}
bad = 0
if len(json.loads(Path(facts).read_text(encoding="utf-8"))["asked_about"]) == 1: del tests["one left out"]  # one passage only: nothing to leave out
for i, (k, f) in enumerate(tests.items()):
    L = json.loads(json.dumps(base))
    try: f(L)
    except AssertionError as e: print(f"{k:20} SKIPPED ({e})"); bad += 1; continue
    p = W / f"t{i}.jsonl"; p.write_text("\n".join(json.dumps(m, ensure_ascii=False) for m in L) + "\n", encoding="utf-8", newline="\n")
    r = subprocess.run([sys.executable, "-B", land, str(p), ptr, ask, rel, facts, at, ub, ua, str(W / f"o{i}.json")], capture_output=True, text=True, encoding="utf-8")
    ok = (r.returncode == 0) == (k == "untouched"); bad += not ok; print(f"{k:20} {'as it should' if ok else 'WRONG'} | {'taken' if r.returncode == 0 else (r.stderr.strip().splitlines() or ['?'])[-1][:110]}")
print("ALL HOLD" if not bad else f"{bad} WRONG"); sys.exit(bool(bad))
