"""Launch messages of KR1-KR8, from the after-close message layout of launch_message_B1.txt. usage: build_kr_msgs.py SP BRIEFS_DIR OUT_DIR LANES   (uses SP's own launch check; the brief lines name SP/Rom/review)"""
import hashlib, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; SP, BD, OD = (Path(x) for x in sys.argv[1:4]); sys.path.insert(0, str(SP / "campaign")); import _launch_message_check as C
P = (SP / "Rom/review/launch_message_B1.txt").read_text(encoding="utf-8").split("\n\n"); old = "this lane reads one stretch of the text and divides it into reading passages; it changes no file of the book and writes only in OUT"; assert P[0].count(old) == 1 and P[1].startswith("AUTHORITY (")
for K in sys.argv[4].split(","):
    n = "BRIEF_%s.md" % K; t = (BD / n).read_bytes(); q = list(P); q[0] = q[0].replace(old, "this lane checks whether the recorded reasons for some passages are real and the record of them true; it changes no file of the book and writes only in OUT"); q[1] = C.after_close_paragraph("Rom", SP.parent, n); s = "\n\n".join(q)
    s, k = re.subn(r"(?m)^BRIEF: .*$", lambda m: "BRIEF: %s sha256 %s" % (str(SP / "Rom/review" / n).replace("/", "\\"), hashlib.sha256(t).hexdigest()), s); s, j = re.subn(r"(?m)^EFFICIENCY-OUT: .*$", lambda m: re.search(rb"(?m)^EFFICIENCY-OUT: .*$", t)[0].decode(), s); s, c = re.subn(r"(?m)^EFFICIENCY-CONTRACT: .*$", lambda m: re.search(rb"(?m)^EFFICIENCY-CONTRACT: .*$", t)[0].decode(), s); assert k == j == c == 1 and "B1" not in s
    with open(OD / ("launch_message_%s.txt" % K), "xb") as h: h.write(s.encode("utf-8"))
    print(K, len(s), hashlib.sha256(s.encode()).hexdigest()[:12])
