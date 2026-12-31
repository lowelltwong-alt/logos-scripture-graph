"""Write a run_steps.py STEPS.json for Acts installs: each --mkdir REL becomes a guarded_mkdir_acts.py step (in the order given, parents first); all --pair
SRC=REL become ONE guarded_install_acts.py step (create-only), with each source's sha256 computed here from its bytes; each --replace SRC=REL becomes one
gated_replace_acts.py step with the target's current sha256 as expect-before. Steps run from sp_durable (SP), unpiped.
usage: mk_install_steps.py STEPS.json SP [--mkdir REL ...] [--pair SRC=REL ...] [--replace SRC=REL ...]"""
import hashlib, json, sys
from pathlib import Path
out, sp, a = sys.argv[1], sys.argv[2], sys.argv[3:]; PY = ["python", "-X", "utf8", "-B"]; steps, pairs, i = [], [], 0
h = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()  # noqa: E731
# Preflight (2026-12-22, after a replace landed and the pairs step was then refused for one CRLF source): every source of --pair and --replace is checked for
# CR and BOM, and every --pair target for absence, BEFORE any step is written; and the steps run mkdir, then pairs, then replaces, so a record that cites a
# new file can never land before that file.
bad = []
for j in range(0, len(a) - 1, 2):
    if a[j] in ("--pair", "--replace"):
        s, r = a[j + 1].split("=", 1); b = Path(s).read_bytes() if Path(s).is_file() else None
        if b is None: bad.append("missing source " + s)
        elif b"\r" in b or b.startswith(b"\xef\xbb\xbf"): bad.append("CR or BOM in " + s)
        if a[j] == "--pair" and (Path(sp) / "Acts" / r).exists(): bad.append("pair target exists " + r)
if bad: raise SystemExit("REFUSED before any step was written: " + "; ".join(bad))
reps = []
while i < len(a):
    f, v = a[i], a[i + 1]; i += 2
    if f == "--mkdir": steps.append([{"cwd": sp}] + PY + ["Acts/fix_pass/tools/guarded_mkdir_acts.py", v])
    elif f == "--pair": s, r = v.split("=", 1); pairs.append("%s=%s=%s" % (s, r, h(s)))
    elif f == "--replace": s, r = v.split("=", 1); reps.append([{"cwd": sp}] + PY + ["Acts/p0_scripts/gated_replace_acts.py", "--pair", "%s=%s=%s=%s" % (s, r, h(Path(sp) / "Acts" / r), h(s))])
    else: raise SystemExit("REFUSED: unknown flag %s" % f)
if pairs: steps.append([{"cwd": sp}] + PY + ["Acts/p0_scripts/guarded_install_acts.py"] + [x for p in pairs for x in ("--pair", p)])
steps += reps
Path(out).write_text(json.dumps(steps, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"); print("steps", len(steps), "pairs", len(pairs))
