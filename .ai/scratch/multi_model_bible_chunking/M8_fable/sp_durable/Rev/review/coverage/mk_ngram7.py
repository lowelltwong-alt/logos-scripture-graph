"""mk_ngram7.py OUT: scratch copy of Rev/tools/ngram7.py with the class ruling's exemptions (eight staged file names, four exact phrases) as SEGMENT BREAKS beside the licence strings. For testing; the installed tool is untouched."""
import json, sys, hashlib
from pathlib import Path
T = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev\tools"); src = (T / "ngram7.py").read_text(encoding="utf-8"); H = Path(__file__).resolve().parents[1]
rw = json.loads((H / "lane_WBC/ruling_WBC.json").read_text(encoding="utf-8"))["repeated_wording"]
names = ["pmarks_Rev.json", "rev_device_inventory.json", "Rev_rp.txt", "Rev_sbl.txt", "book_strategy_Rev.md", "strategy_plan_Rev.json", "Rev_web_clean.txt"]
ph = sorted({w for x in rw["runs"] for w in (x["exempt_exact_words"] or []) if w != "none"}); print("phrases", ph); extra = json.loads(sys.argv[2]) if len(sys.argv) > 2 else []
a = 'LICENCE_STRINGS = ("Robinson-Pierpont Byzantine Textform (Unlicense)", "SBLGNT (CC BY 4.0)")'; assert src.count(a) == 1
src = src.replace(a, a[:-1] + "".join(", " + json.dumps(x) for x in sorted(set(names + extra), key=len, reverse=True) + ph) + ")"); b = "sys.path.insert(0, str(Path(__file__).resolve().parent))"; assert src.count(b) == 1
src = src.replace(b, "sys.path.insert(0, %r)" % str(T)).replace("Path(__file__).resolve()", "Path(%r)" % str(T / "ngram7.py")); Path(sys.argv[1]).write_text(src, encoding="utf-8", newline="\n"); print("written", hashlib.sha256(src.encode()).hexdigest()[:12])
