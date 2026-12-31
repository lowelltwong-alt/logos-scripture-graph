import hashlib, json, re, subprocess, sys, os
from pathlib import Path
O = Path(r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_DTF2"); SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
T = Path(r"C:\Users\lowel\.claude\projects\C--Users-lowel-OneDrive-Desktop-Git-Projects-03-World-View\8630de85-4b08-4408-acf2-ccbe763580e7\subagents\agent-aeba531111f80e7ed.jsonl")
sha = lambda b: hashlib.sha256(b).hexdigest(); res = {}
files = sorted(p.relative_to(O).as_posix() for p in O.rglob("*") if p.is_file()); res["out_files"] = files
for n in ("find_test_DTF2.json", "DTF2_result.json"):
    b = (O / n).read_bytes(); json.loads(b); res[n] = {"sha256": sha(b), "bytes": len(b), "crlf": b.count(b"\r\n")}
F = json.loads((O / "find_test_DTF2.json").read_text(encoding="utf-8")); res["keys"] = sorted(F); res["index_sha256_ok"] = F.get("index_sha256") == sha((SP / "Rom/decision_trail/index/decision_index_Rom.v1.jsonl").read_bytes())
calls, results, uses = [], [], {}
for l in T.read_text(encoding="utf-8").splitlines():
    m = json.loads(l).get("message") or {}; c = m.get("content")
    for b in c if isinstance(c, list) else []:
        if b.get("type") == "tool_use": s = b["input"].get("command") or b["input"].get("file_path") or ""; calls.append({"tool": b["name"], "what": s}); uses[b["id"]] = s
        if b.get("type") == "tool_result":
            q = b.get("content"); q = q if isinstance(q, str) else "\n".join(x.get("text", "") for x in q or [] if isinstance(x, dict)); results.append((uses.get(b.get("tool_use_id"), ""), q))
res["tool_calls"] = [{"tool": c["tool"], "what": c["what"][:230]} for c in calls]
sd = [c for c in calls if "show_decision.py" in c["what"]]; res["show_decision_calls"] = len(sd); res["help_calls"] = sum("--help" in c["what"] for c in sd)
res["uses_full"] = any("--full" in c["what"] for c in calls); res["uses_trail"] = any("--trail" in c["what"] for c in sd)
res["listing_or_glob"] = [c["what"][:120] for c in calls if re.search(r"\b(ls|dir|Get-ChildItem|gci|find|glob|Test-Path)\b|\*", c["what"])]
st = F.get("steps", []); res["steps_recorded"] = len(st)
res["steps_matched_to_calls"] = [{"n": s.get("n"), "found_in_a_call": any(re.sub(r"\s+", " ", a).strip("` ") and all(tok in c["what"] for tok in re.findall(r"--\w+(?: [^\s-][^\s]*)?", str(s.get("command")))) for c in sd for a in [str(s.get("command"))])} for s in st]
env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1"); IDX = SP / "Rom/decision_trail/index/decision_index_Rom.v1.jsonl"; pages = ""
for a in (["--hardest", "5", "--book", "Rom"], ["--unit", F.get("answer_decision_id", "")]):
    pages += subprocess.run([sys.executable, "-B", str(SP / "campaign/decision_index/show_decision.py"), "--index", str(IDX), *a], capture_output=True, text=True, encoding="utf-8", env=env, cwd=str(SP)).stdout
sq = lambda s: re.sub(r"\s+", " ", s).strip(); P = sq(pages); IX = sq(IDX.read_text(encoding="utf-8"))
qs = F.get("quotes", []); res["quotes"] = [{"q": (q if isinstance(q, str) else json.dumps(q))[:90], "in_page": sq(q if isinstance(q, str) else json.dumps(q)) in P} for q in qs]
res["answer"] = {k: F.get(k) for k in ("answer_decision_id", "span", "who_decided", "still_open")}; res["hard_to_follow"] = F.get("hard_to_follow"); res["could_not_find"] = F.get("could_not_find")
Path("land_check.json").write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
print(json.dumps({k: res[k] for k in ("out_files", "index_sha256_ok", "show_decision_calls", "help_calls", "uses_full", "uses_trail", "listing_or_glob", "steps_recorded", "steps_matched_to_calls")}, ensure_ascii=False)[:1500])
print("calls", len(calls), [c["tool"] for c in calls]); print("quotes in page", sum(x["in_page"] for x in res["quotes"]), "of", len(qs)); print({n: res[n] for n in ("find_test_DTF2.json", "DTF2_result.json")})
