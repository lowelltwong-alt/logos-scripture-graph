"""Brief template v7 and builder v7 for readers K27 on (2026-12-29). K25 walked every verse of Acts with the word lookup: the command ran past the tool's time limit, went to the background, and the
reader opened that command's own .output file, which the brief forbids. The brief had not told it of --full, nor what to do with a long command. Every replacement must match the stated number
of times. Create-only.   usage (from SP): port_v9.py OUT"""
import hashlib, sys
from pathlib import Path
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True); TL = Path("Acts/fix_pass/tools"); h = lambda s: hashlib.sha256((TL / s).read_bytes()).hexdigest()  # noqa: E731
def port(src, dst, head, reps):
    b = (TL / src).read_bytes(); t = b.decode("utf-8"); assert b"\r" not in b
    for old, new, n in reps:
        assert t.count(old) == n, (src, t.count(old), old[:90]); t = t.replace(old, new)
    p = out / dst; assert not p.exists(), dst; p.write_bytes((head % h(src) + t).encode("utf-8")); print(dst, hashlib.sha256(p.read_bytes()).hexdigest()[:12])
S1, S2 = "BRIEF_RECORD_ACTS.v6.template.md", "build_record_launch_acts_v6.py"
OLD = "or `rules` (run `rules` once, first).\n"
NEW = OLD + ("`word G2718 --full` prints every verse with nothing cut off; for a phrase, look up only the verses of its rarest word. Never walk the whole book verse by verse: a command that runs longer than about "
             "two minutes is moved to the background, and its `.output` file is one you may not open. A script of yours writes its result to a file under `{{OUT}}/work`, and you read that file. "
             "If a command goes to the background all the same, do not poll it: wait for its notice.\n")
port(S1, "BRIEF_RECORD_ACTS.v7.template.md", "<!-- v7 (the lookup's --full, and what to do with a long command), made by port_v9.py from BRIEF_RECORD_ACTS.v6.template.md sha256 %s -->\n", [(OLD, NEW, 1)])
port(S2, "build_record_launch_acts_v7.py", "# v7 (brief template v7, readers K27 on), made by port_v9.py from build_record_launch_acts_v6.py sha256 %s\n",
     [('TEMPLATE = "BRIEF_RECORD_ACTS.v6.template.md"', 'TEMPLATE = "BRIEF_RECORD_ACTS.v7.template.md"', 1), ("usage: build_record_launch_acts_v6.py", "usage: build_record_launch_acts_v7.py", 1)])
