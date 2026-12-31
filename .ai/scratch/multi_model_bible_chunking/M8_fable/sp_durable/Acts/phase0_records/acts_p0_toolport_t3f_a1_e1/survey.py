"""Bounded survey: baseline stage summary + grep-like views of named files. usage: survey.py FILE REGEX [MAX] ..."""
import hashlib, json, os, re, sys
OUT = os.path.dirname(os.path.abspath(__file__))
if sys.argv[1] == "baseline":
    raw = open(os.path.join(OUT, "stage0_report.raw"), "rb").read().decode("utf-8-sig", "replace")
    d = json.loads(raw)
    files = {}
    for n in ["check_marks.py", "normalize_greek_in_json.py", "run_validator_suite.py", "_test_marks_tools_acts.py"]:
        b = open(os.path.join(OUT, "stage0", n), "rb").read()
        files[n] = {"sha256": hashlib.sha256(b).hexdigest(), "adapter_sha16": d["tools"][n]["sha256"], "crlf": b.count(b"\r\n")}
    base = {"residual_count": d["residual_count"], "files": files, "note": "stage0 run 1/4; stdout captured by a PowerShell redirect (BOM); parsed with utf-8-sig"}
    with open(os.path.join(OUT, "baseline_stage.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(base, f, indent=1); f.write("\n")
    print(json.dumps(base))
    args = sys.argv[2:]
else:
    args = sys.argv[1:]
i = 0
while i < len(args):
    path, rx, mx = args[i], re.compile(args[i + 1]), int(args[i + 2])
    i += 3
    p = path if os.path.isabs(path) else os.path.join(OUT, path)
    n = 0
    print("== %s /%s/" % (os.path.basename(p), rx.pattern))
    for k, line in enumerate(open(p, encoding="utf-8").read().splitlines(), 1):
        if rx.search(line):
            print("%d: %s" % (k, line.rstrip()[:150]))
            n += 1
            if n >= mx:
                print("... capped"); break
