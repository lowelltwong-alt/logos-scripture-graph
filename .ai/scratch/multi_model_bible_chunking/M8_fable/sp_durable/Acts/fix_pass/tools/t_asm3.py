"""Test assemble_record_check_acts_v3.py on K6's real answers (LF copies): same report as v2; --so-far on part-finished folders; planted faults are named. usage (from SP): t_asm3.py V3 SRC_DIR"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); v3, src = sys.argv[1], Path(sys.argv[2]); PK = "Acts/review/record_check/packet_v3"; V2 = "Acts/fix_pass/tools/assemble_record_check_acts_v2.py"; bad = 0
def go(tool, files, extra=(), edit=None):
    d = Path(tempfile.mkdtemp(prefix="asm3_")); [shutil.copy(src / f, d / f) for f in files]
    if edit: p = d / edit[0]; t = p.read_text(encoding="utf-8"); assert edit[1] in t, edit; p.write_bytes(t.replace(edit[1], edit[2], 1).encode("utf-8"))
    r = subprocess.run([sys.executable, "-B", tool, "--todo", PK + "/todo_K6.json", "--packet", PK, "--dir", str(d), "--attempt", "acts_record_K6_a1", "--out", str(d / "out.json"), *extra], capture_output=True, text=True, encoding="utf-8")
    return r.returncode, (r.stdout + r.stderr).strip(), json.loads((d / "out.json").read_text(encoding="utf-8")) if (d / "out.json").exists() else None
ALL = sorted(f.name for f in src.glob("[GE][0-9][0-9].json")); a, b = go(V2, ALL), go(v3, ALL); same = {k for k in a[2] if a[2][k] != b[2][k]}
def say(name, ok, why=""): global bad; bad += not ok; print("ok " if ok else "BAD", name, "|", why[:210])
say("same report as v2 but for the tool's name", a[0] == b[0] == 0 and same == {"assembled_by"}, str(same))
P1 = ["G17.json"]; r = go(v3, P1, ["--so-far"]); say("G17 only", r[0] == 0 and "E17.json, G23.json" in r[1] and r[2] is None, r[1])
r = go(v3, P1 + ["E17.json"], ["--so-far"]); say("part 17 done", r[0] == 0 and r[2] is None and "Still to come: G23.json, E23.json" in r[1], r[1])
r = go(v3, ALL, ["--so-far"]); say("all, so far", r[0] == 0 and r[2] is None and "without --so-far" in r[1], r[1])
r = go(v3, P1); say("part only, without --so-far, is refused", r[0] == 1 and "E17.json is missing" in r[1], r[1])
r = go(v3, P1, ["--so-far"], ("G17.json", '"seam_words": ["', '"seam_words": ["Q_NOT_THERE ')); say("a bad seam word in G17 is named", r[0] == 1 and "seam words" in r[1], r[1])
r = go(v3, P1 + ["E17.json"], ["--so-far"], ("E17.json", '"old": "', '"old": "zzz ')); say("a bad old in E17 is named", r[0] == 1 and "old does not stand" in r[1], r[1])
print("cases wrong:", bad); sys.exit(1 if bad else 0)
