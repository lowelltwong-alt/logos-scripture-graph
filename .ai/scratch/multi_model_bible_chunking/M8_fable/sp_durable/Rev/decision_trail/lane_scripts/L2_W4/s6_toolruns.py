import json, io, sys, re
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W4\work"
p = W + r"\tool_runs.json"
t = [x for x in json.load(io.open(p, encoding="utf-8")) if "corrected" not in x["args"]]
def grab(fn, keys):
    s = io.open(W + "\\" + fn, encoding="utf-8", errors="replace").read()
    out = []
    for k in keys:
        m = re.search(r'"%s":\s*("[^"]*"|\[[^\]]*\]|[^,\n}]+)' % k, s)
        out.append("%s %s" % (k, m.group(1).strip().strip('"') if m else "?"))
    return "; ".join(out)
rc = dict(a.split("=") for a in sys.argv[1:])
t.append({"tool": "Rev/tools/run_validator_suite.py", "args": "work/W4_rows_corrected.jsonl (the private copy with this lane's 6 exact corrections applied)", "rc": int(rc["suite"]),
          "result": grab("c_suite.txt", ["hard_status", "triage_flags", "citation_sweep", "greek_normalize_dryrun", "web_quotes", "refs_mirror", "mark_symmetry", "universals", "ngram7", "cap_sweep", "register", "role_tokens", "placeholders"])})
t.append({"tool": "Rev/tools/check_marks.py", "args": "work/W4_rows_corrected.jsonl", "rc": int(rc["marks"]), "result": grab("c_marks.txt", ["status", "flag_count", "warn_count"])})
t.append({"tool": "Rev/writer_lanes/_validate_writer_part_rev.py", "args": "work/W4_rows_corrected.jsonl --part W4", "rc": int(rc["part"]), "result": grab("c_part.txt", ["verdict", "tiling", "problems", "warnings"])})
io.open(p, "w", encoding="utf-8", newline="\n").write(json.dumps(t, ensure_ascii=False, indent=1) + "\n")
print("tool_runs entries", len(t)); [print("  ", x["tool"], "|", x["args"][:40], "|", x["rc"], "|", x["result"][:260]) for x in t[-3:]]
