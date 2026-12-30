"""Runs the saved copy of the lean closer without editing it. The saved copy looks for the English text by its own folder depth, which is wrong where it is kept, so this sets the path.
usage, from SP: run_closer.py [the closer's own options]"""
import sys
from pathlib import Path
SP = Path(__file__).resolve().parents[2]; M8 = SP.parent; T = SP / "Luke/scratch_rescue/files/luke_w/main_checks_223829"; sys.path.insert(0, str(T))
import lean_quality_check as lqc  # noqa: E402
lqc.M8 = M8; lqc.WEB_ZIP = M8.parents[3] / "data/raw/bible/eng-web/usfm/eng-web_usfm.zip"
if not lqc.WEB_ZIP.is_file(): sys.exit("REFUSED: no English text at %s" % lqc.WEB_ZIP.name)
import lean_close_book as C  # noqa: E402
if "--m8-root" not in sys.argv: sys.argv += ["--m8-root", str(M8)]
sys.exit(C.main())
