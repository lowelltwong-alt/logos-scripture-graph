# -*- coding: utf-8 -*-
# PB W8 boss lane: run the pinned RUN tools on the private copies; applier with --digest-only on the draft ruling.
import json, os, subprocess, sys

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W8"
W = OUT + "\\work"
T = SP + "\\Rev\\tools\\"
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8")

def run(args):
    p = subprocess.run([sys.executable, "-B"] + args, capture_output=True, text=True, encoding="utf-8", env=env, cwd=W)
    return p.returncode, p.stdout or "", p.stderr or ""

def parse(out):
    try:
        return json.loads(out)
    except ValueError:
        pass
    for line in reversed([x for x in out.split("\n") if x.strip()]):
        try:
            return json.loads(line)
        except ValueError:
            continue
    return None

def summ(o, lim):
    if not isinstance(o, dict):
        return str(o)[:lim]
    parts = []
    for k, v in o.items():
        if isinstance(v, (str, int, float, bool)) or v is None:
            s = str(v)
            if len(s) <= 70:
                parts.append("%s=%s" % (k, s))
        elif isinstance(v, list):
            parts.append("%s[%d]" % (k, len(v)))
            if v and k in ("problems", "flags", "warnings", "warns", "errors", "refusals"):
                parts.append("first=%s" % json.dumps(v[0], ensure_ascii=False)[:220])
        elif isinstance(v, dict):
            inner = []
            for a, b in v.items():
                if isinstance(b, (str, int, float, bool)):
                    inner.append("%s=%s" % (a, str(b)[:30]))
                elif isinstance(b, dict):
                    st = b.get("status") or b.get("verdict")
                    extra = ""
                    for kk in ("flags", "count", "n_flags", "problems"):
                        if kk in b:
                            x = b[kk]
                            extra = "(%s)" % (len(x) if isinstance(x, list) else x)
                            break
                    inner.append("%s:%s%s" % (a, st if st is not None else "..", extra))
                elif isinstance(b, list):
                    inner.append("%s[%d]" % (a, len(b)))
            parts.append("%s{%s}" % (k, ", ".join(inner)[:420]))
    return "; ".join(parts)[:lim]

results = []
for which, f, lim in (("landed", W + "\\W8_rows.jsonl", 330), ("corrected", W + "\\W8_rows_corrected.jsonl", 620)):
    jobs = [
        ("check_tiling.py", [T + "check_tiling.py", f, "--range", "Rev.17.1-Rev.19.10"]),
        ("citation_sweep.py", [T + "citation_sweep.py", f]),
        ("check_marks.py", [T + "check_marks.py", f]),
        ("_validate_writer_part_rev.py", [SP + "\\Rev\\writer_lanes\\_validate_writer_part_rev.py", f, "--part", "W8"]),
        ("run_validator_suite.py", [T + "run_validator_suite.py", f]),
    ]
    for name, args in jobs:
        rc, out, err = run(args)
        open(W + "\\tool_%s_%s.txt" % (name.replace(".py", ""), which), "w", encoding="utf-8", newline="\n").write(out.replace("\r", "") + "\n--STDERR--\n" + err.replace("\r", ""))
        o = parse(out)
        s = summ(o, lim) if o is not None else ("UNPARSED: " + (out.strip() or err.strip())[-lim:])
        results.append({"tool": name, "args": "work\\" + os.path.basename(f) + ((" " + " ".join(args[2:])) if len(args) > 2 else ""), "rc": rc, "result": s, "which": which})
        print("%s | %s | rc=%d | %s" % (which, name, rc, s))
draft = W + "\\draft_ruling_PB_W8.json"
rc, out, err = run([SP + "\\Rev\\review\\apply_part_ruling.py", "--part", "W8", "--ruling", draft, "--digest-only"])
o = parse(out)
if isinstance(o, dict):
    s = "verdict=%s; writes=%s; corrections_applied=%d; result_sha256=%s; equals_expected=%s%s" % (o.get("verdict"), o.get("writes"), len(o.get("corrections_applied") or []), o.get("result_sha256"), o.get("equals_expected"), ("; stage=%s; reason=%s" % (o.get("stage"), o.get("reason"))) if o.get("verdict") == "REFUSED" else "")
else:
    s = "UNPARSED: " + (out.strip() or err.strip())[-400:]
results.append({"tool": "apply_part_ruling.py", "args": "--part W8 --ruling work\\draft_ruling_PB_W8.json --digest-only", "rc": rc, "result": s, "which": "draft"})
print("draft | apply_part_ruling.py | rc=%d | %s" % (rc, s))
open(W + "\\tool_results.json", "w", encoding="utf-8", newline="\n").write(json.dumps(results, ensure_ascii=False, indent=1) + "\n")
