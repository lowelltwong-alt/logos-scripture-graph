"""Port Luke's fix and confirm kit to Matthew: token changes only, each counted; Luke's folder is read, never written. usage: port_fix_kit_matt.py SP OUT_DIR"""
import re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); A, O = Path(sys.argv[1]) / "Luke/review", Path(sys.argv[2])
FIX = [("luke_lib", "matt_lib"), ("luke_%s_a1", "matt_%s_a1"), ("BRIEF_W11", "BRIEF_W12"), ("Luke.1.1-Luke.24.53", "Matt.1.1-Matt.28.20"), ("luke_device", "matt_device"), ("(23:1-24:53)", "(27:32-28:20)"), ("eleven parts", "twelve parts")]
for f in ("check_fix_pass.py", "build_fix_confirm_launch.py", "BRIEF_FIX.template.md", "BRIEF_CONFIRM.template.md", "mk_confirm_packet.py", "assemble_confirm.py", "test_fix_tools.py"):
    t = (A / f).read_text(encoding="utf-8"); n = {}
    for a, b in FIX: n[a] = t.count(a); t = t.replace(a, b)
    t, p = re.subn(r"(?<=[/\\_\"'])Luke(?=[/\\_.\"'])|(?<=--book )Luke|\bLuke(?=[/\\_.][\w%{<])|(?<=[/\\_\"'])Luke\b", "Matt", t); t, q = re.subn(r"\bLuke\b", "Matthew", t)
    (O / f).write_bytes(t.encode("utf-8")); print(f, {k: v for k, v in n.items() if v}, "paths", p, "prose", q, "left", re.findall(r"[^ ]*[Ll]uke[^ ]*", t)[:6])
    print("   prose:", [m.group(0)[:90] for m in re.finditer(r".{0,35}\bMatthew\b.{0,30}", t)][:12])
