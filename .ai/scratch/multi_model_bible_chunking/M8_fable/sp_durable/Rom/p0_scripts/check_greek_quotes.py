"""Independent check: every Greek run of 2+ words in a markdown file occurs byte-exact (after NFC) in RP or SBLGNT Romans.
usage: check_greek_quotes.py MD"""
import json, re, sys, unicodedata
from pathlib import Path

ROM = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rom")
nfc = lambda s: unicodedata.normalize("NFC", s)  # noqa: E731
wit = {w: nfc("\n".join(l.split("\t", 1)[1] for l in (ROM / f).read_text(encoding="utf-8").splitlines()))
       for w, f in (("rp", "Rom_rp.txt"), ("sbl", "Rom_sbl.txt"))}
GW = r"[\u0370-\u03ff\u1f00-\u1fff\u2e00-\u2e05\u02bc\u2019]+"
RUN = re.compile(GW + r"(?:[ ,·.;]+" + GW + r")+")
md = nfc(Path(sys.argv[1]).read_text(encoding="utf-8"))
runs = [m.group(0).strip(" ,·.;") for m in RUN.finditer(md)]
miss = [r for r in runs if not any(r in t for t in wit.values())]
print(json.dumps({"greek_runs": len(runs), "found": len(runs) - len(miss), "missing": miss[:15]}, ensure_ascii=False))
sys.exit(1 if miss else 0)
