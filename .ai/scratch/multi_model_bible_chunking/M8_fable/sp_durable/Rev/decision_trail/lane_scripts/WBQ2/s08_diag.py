"""Diagnose: full problem list of the part validator on a corrected copy, and which suite member's flags changed."""
import json, os, subprocess, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBQ2\work"
PV = os.path.join(SP, "Rev", "writer_lanes", "_validate_writer_part_rev.py")
env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1", PYTHONIOENCODING="utf-8")
for part in sys.argv[1:]:
    p = subprocess.run([sys.executable, "-B", PV, os.path.join(WORK, "corr_%s_rows.jsonl" % part), "--part", part],
                       capture_output=True, text=True, encoding="utf-8", cwd=WORK, env=env)
    try:
        o = json.loads(p.stdout)
        print(part, "verdict", o.get("verdict"))
        for x in o.get("problems", []):
            print("   PROBLEM", x[:700])
    except Exception:
        print(part, p.stdout[-1500:])
    reps = {}
    for tag in ("base", "corr"):
        with open(os.path.join(WORK, "%s_%s_rows.jsonl.validator_report.json" % (tag, part)), "r", encoding="utf-8") as f:
            reps[tag] = json.load(f)
    for member in reps["base"]:
        b, c = reps["base"][member], reps["corr"].get(member)
        if member == "rows_file" or b == c:
            continue
        if not isinstance(b, dict):
            print("   DIFF", member, str(b)[:200], "->", str(c)[:200])
            continue
        for k in sorted(set(b) | set(c)):
            if b.get(k) != c.get(k):
                bv, cv = b.get(k), c.get(k)
                if isinstance(bv, list) and isinstance(cv, list):
                    def key(x):
                        if isinstance(x, dict):
                            x = {a: b2 for a, b2 in x.items() if a not in ("file", "path", "repeats_in_row")}
                        return json.dumps(x, ensure_ascii=False, sort_keys=True)
                    bs = {key(x) for x in bv}
                    new = [x for x in cv if key(x) not in bs]
                    if not new and len(bv) == len(cv):
                        continue
                    print("   DIFF", member, k, "len", len(bv), "->", len(cv), "new:", json.dumps(new, ensure_ascii=False)[:900])
                else:
                    print("   DIFF", member, k, json.dumps(bv, ensure_ascii=False)[:300], "->", json.dumps(cv, ensure_ascii=False)[:300])
