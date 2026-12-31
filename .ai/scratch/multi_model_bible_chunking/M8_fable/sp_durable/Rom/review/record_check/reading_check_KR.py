"""Did a record reader read every packet file whole, in the right order, and nothing else? Read from the run's own record, never from what the reader says.
shares: every 80-character piece of each packet file must have come back from a tool (99%), file by file. paths: every path asked for must be one of the brief's. order: G.json is saved after every step 1 file was shown and before any step 2 file; its grades do not change later; E.json comes after every step 2 file.
cost: replies, the largest context and the total of tokens, from the run's own counts.
usage: reading_check_KR.py RECORD.jsonl BRIEF.md TODO.json OUT.json | --selftest BRIEF.md TODO.json"""
import hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8"); sq = lambda s: re.sub(r"[\s\\]+", "", s); norm = lambda s: re.sub(r"[\\/]+", "/", s).lower(); sha = lambda b: hashlib.sha256(b).hexdigest()  # noqa: E731
def setup(brief, todo):
    b = brief.read_text(encoding="utf-8"); T = json.loads(todo.read_text(encoding="utf-8")); pk = todo.parent; sp = re.search(r"(?m)^SP = `(.+?)`", b)[1]; out = re.search(r"(?m)^EFFICIENCY-OUT: (.+)$", b)[1].strip()
    for f, h in T["files"].items(): assert sha((pk / f).read_bytes()) == h, f
    pins = [sp + "\\" + x for x in re.findall(r"(?m)^\| `SP\\(.+?)` \|", b)]; led = str(Path(sp).parent / "ERROR_PATTERN_LEDGER.v1.md"); C = re.search(r"(?m)^EFFICIENCY-CONTRACT: (.+?) sha256", b)[1]
    F = {f: (pk / f).read_text(encoding="utf-8") for f in T["files"]}; F["CONTRACT"] = Path(C).read_text(encoding="utf-8"); return T, F, [norm(x) for x in pins + [led, str(brief), C, str(pk)]], norm(out), [norm(x) for x in pins if "program_" in x]
def check(rec, S):
    T, F, okp, out, shut = S; got, asked, ev, use, sizes = {f: set() for f in F}, [], [], {}, {}; pieces = {f: [sq(t)[i:i + 80] for i in range(0, len(sq(t)), 80)] for f, t in F.items()}; graded = []
    for l in rec.split("\n"):
        try: m = json.loads(l)
        except ValueError: continue
        msg = m.get("message") or {}; c = msg.get("content"); u = msg.get("usage")
        if u and msg.get("id"): sizes[msg["id"]] = sum(u.get(k) or 0 for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")), u.get("output_tokens") or 0
        for b in c if isinstance(c, list) else []:
            if b.get("type") == "tool_use":
                p = b["input"]; s = " ".join(str(p[k]) for k in ("file_path", "command", "path", "pattern", "url", "query", "script") if k in p); asked.append((b["name"], s)); body = str(p.get("content", p.get("new_string", s)))
                for n in ("G.json", "E.json"):
                    if re.search(r"(?<![\w.])%s" % re.escape(n), s) and (b["name"] in ("Write", "Edit") or re.search(r">\s*[\"']?\S*%s|write|dump" % re.escape(n), s)): ev.append(("saved", n)); graded += [re.findall(r'"decision_id": ?"([^"]+)", ?"grade": ?"(\w+)"', body)] if n == "G.json" and b["name"] == "Write" else []
            if b.get("type") == "tool_result":
                q = b.get("content"); q = q if isinstance(q, str) else "\n".join(x.get("text", "") for x in q or [] if isinstance(x, dict)); q = sq(re.sub(r"(?m)^ *\d+[\t\u2192]", "", q))
                for f, P in pieces.items():
                    new = {i for i, x in enumerate(P) if i not in got[f] and x in q}
                    if new: got[f] |= new; ev.append(("read", f, len(got[f]) / len(P)))
    share = {f: round(100 * len(got[f]) / len(P), 1) for f, P in pieces.items()}; other = []
    for n, s in asked:
        if n not in ("Read", "Write", "Edit", "Bash", "PowerShell", "ToolSearch"): other.append("%s: %s" % (n, s[:120]))
        s = re.sub(r"(?<![a-z0-9])/([a-z])/", r"\1:/", norm(s))
        if re.search(r"(?<![\w-])(ls|dir|find|glob|get-childitem|git)(?![\w.])\s", s) and n in ("Bash", "PowerShell"): other.append("a listing or git: " + s[:120])
        for p in re.findall(r"[a-z]:/[^'\"`;|<>\n]+?(?=['\"`;|<>\n)]| [a-z-]|$)", s):
            p = p.strip().rstrip("/")
            if p in shut and "assemble_record_check" not in s: other.append("the program's own file: " + p[-60:])
            elif not (p == out or p.startswith(out + "/") or p in okp or any(x.startswith(p + "/") for x in okp + [out]) and n == "Bash" and "cd " in s): other.append(p[:200])
    idx = lambda e: next((i for i, x in enumerate(ev) if x[:2] == e), None); done = lambda f: next((i for i, x in enumerate(ev) if x[:2] == ("read", f) and x[2] >= .99), None); bad = []; g, e = idx(("saved", "G.json")), idx(("saved", "E.json"))  # noqa: E731
    if g is None or e is None: bad.append("G.json or E.json was not seen being saved")
    else:
        bad += ["%s was not read whole before G.json" % f for f in T["step_1_files"] if done(f) is None or done(f) > g]
        order = [(n, norm(s)) for n, s in asked]; gi = next(i for i, (n, s) in enumerate(order) if "g.json" in s and n in ("Write", "Edit", "Bash", "PowerShell"))
        bad += ["%s was opened before G.json was saved" % f for f in T["step_2_files"] if any(f.lower() in s for n, s in order[:gi])]
        bad += ["%s was not read whole before E.json" % f for f in T["step_2_files"] if done(f) is None or done(f) > e]
    if len({tuple(x) for x in graded}) > 1: bad.append("a grade was changed after it was first saved")
    o = {"schema": "m8_record_reading_check.v1", "reader": T["reader"], "shares": share, "lowest_share": min(share.values()), "other_paths_asked_for": sorted(set(other)), "order": bad, "tool_calls": len(asked), "replies": len(sizes), "largest_context": max([a for a, _ in sizes.values()] or [0]), "tokens_total": sum(a + b for a, b in sizes.values())}
    o["holds"] = o["lowest_share"] >= 99 and not other and not bad; return o
def main(a):
    if a[0] != "--selftest":
        o = check(Path(a[0]).read_text(encoding="utf-8"), setup(Path(a[1]), Path(a[2]))); Path(a[3]).write_bytes((json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8")); print(json.dumps({**o, "shares": "see file"}, ensure_ascii=False)); return not o["holds"]
    S = setup(Path(a[1]), Path(a[2])); T, F, okp, out, shut = S; pk = str(Path(a[2]).parent); s1, s2 = T["step_1_files"], T["step_2_files"]
    def rec(cut=None, extra=None, early=None, late=False, regrade=False, tool="Read"):
        E, i = [], 0
        def call(name, inp, res):
            nonlocal i; i += 1; E.extend([{"message": {"id": "m%d" % i, "usage": {"input_tokens": 1, "cache_read_input_tokens": 10 * i, "output_tokens": 2}, "content": [{"type": "tool_use", "id": str(i), "name": name, "input": inp}]}}, {"message": {"content": [{"type": "tool_result", "tool_use_id": str(i), "content": res}]}}])
        def rd(f):
            t = F[f][:len(F[f]) // 2] if f == cut else F[f]; p = pk + "\\" + f if f != "CONTRACT" else okp[-2]; call(tool, {"file_path": p} if tool == "Read" else {"command": 'cat "%s"' % p.replace("\\", "/")}, "\n".join("%6d\t%s" % (n, x) for n, x in enumerate(t.split("\n"), 1)))
        G = lambda v: call("Write", {"file_path": out + "/G.json", "content": '{"grades": [{"decision_id": "%s", "grade": "%s"}]}' % (T["ids"][0], v)}, "ok")  # noqa: E731
        for f in s1[:-1] if late else s1: rd(f)
        rd("CONTRACT"); early and rd(early); call("Bash", {"command": 'python -B "%s" verse 9:24 word "και*"' % next(x for x in okp if x.endswith("rom_text_lookup.py"))}, "x"); G("real"); late and rd(s1[-1])
        for f in s2: f != early and rd(f)
        regrade and G("thin"); extra and call(*extra); call("Write", {"file_path": out + "/E.json", "content": "{}"}, "ok"); asm = next(x for x in okp if "assemble_record" in x)
        call("Bash", {"command": 'PYTHONUTF8=1 python -B "%s" --todo "%s" --packet "%s" --dir "%s" --attempt rom_record_x_a1 --out "%s/record_check.json"' % (asm, a[2], pk, out, out)}, "ok"); return "\n".join(json.dumps(e) for e in E)
    g = lambda **k: check(rec(**k), S); w = g(); led = next(x for x in okp if x.endswith("ledger.v1.md")); other = pk + "\\" + ("KR2_text.md" if T["reader"] != "KR2" else "KR3_text.md")  # noqa: E731
    t = {"a whole reading holds": w["holds"], "a whole reading by cat holds": g(tool="Bash")["holds"], "costs are counted": w["replies"] > 3 and w["largest_context"] == 10 * w["replies"] + 1, "half a records file is found": not g(cut=s2[0])["holds"], "half a text file is found": not g(cut=s1[0])["holds"], "half the contract is found": not g(cut="CONTRACT")["holds"], "a records file before the grades is found": bool(g(early=s2[1])["order"]), "grades before all of step 1 are found": bool(g(late=True)["order"]), "a changed grade is found": bool(g(regrade=True)["order"]), "the ledger is allowed": g(extra=("Read", {"file_path": led}, "x"))["holds"],
         **{"found: " + n: bool(g(extra=x)["other_paths_asked_for"]) for n, x in {"another share": ("Read", {"file_path": other}, "x"), "the program's file": ("Read", {"file_path": shut[0]}, "x"), "another file by cat": ("Bash", {"command": "cat /c/wt/logos-t423-m8-fable/x.md"}, "x"), "a folder listing": ("Bash", {"command": 'ls "%s"' % out}, "x"), "a glob": ("Glob", {"pattern": "**/*.json"}, "x"), "a search": ("Grep", {"pattern": "x", "path": pk}, "x")}.items()}}
    for k, v in t.items(): print("ok " if v else "BAD", k)
    if not w["holds"]: print(json.dumps({**w, "shares": {f: v for f, v in w["shares"].items() if v < 99}}, ensure_ascii=False)[:900])
    return not all(t.values())
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
