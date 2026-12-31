"""gen_toolkit_acts.py asserts ngram7.py's code line by line; follow the installed tag rule (R1, E-109).
usage: patch_gen_toolkit_acts.py SP OUT_FILE"""
import hashlib, sys
from pathlib import Path
b = (Path(sys.argv[1]) / "Acts/tools/gen_toolkit_acts.py").read_bytes(); s = b.decode("utf-8")
a = '"segments = [s] if no_strip else keys_re.split(s)",\n'
n = ('"segments = [s] if no_strip else [p for q in keys_re.split(s) for p in q.split(TAG_BREAK)]",\n'
     '           \'TAG_FIELD, TAG, TAG_BREAK = "strong_or_hebrew_tags_used", re.compile(r"[GH][0-9]{1,5}")\', "TAG.fullmatch(x)",\n')
if s.count(a) != 1: raise SystemExit("REFUSED: %d" % s.count(a))
s = s.replace(a, n); compile(s, "g", "exec"); Path(sys.argv[2]).write_bytes(s.encode("utf-8"))
print(hashlib.sha256(b).hexdigest(), "->", hashlib.sha256(s.encode("utf-8")).hexdigest())
