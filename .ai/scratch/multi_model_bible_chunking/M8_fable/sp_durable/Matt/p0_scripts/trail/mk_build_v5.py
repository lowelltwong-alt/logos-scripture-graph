"""review/build_lean_launch.v5.py from build_lean_launch.v4.py: also lane K69 (decision 113 alone, after the viewer fix). usage: mk_build_v5.py SP OUT (create-only)"""
import sys
from pathlib import Path
b = (Path(sys.argv[1]) / "Matt/review/build_lean_launch.v4.py").read_text(encoding="utf-8")
for old, new in (('choices=["K%d" % n for n in range(53, 69)]', 'choices=["K%d" % n for n in range(53, 70)]'),
                 ('"""The lean record readers K53-K68 of plan v3 with the v4 brief', '"""v5 (mk_build_v5.py): also K69, decision 113 alone after the viewer fix. The lean record readers K53-K68 of plan v3 with the v4 brief')):
    assert b.count(old) == 1, old[:50]; b = b.replace(old, new)
Path(sys.argv[2]).open("x", encoding="utf-8", newline="\n").write(b); print("ok")
