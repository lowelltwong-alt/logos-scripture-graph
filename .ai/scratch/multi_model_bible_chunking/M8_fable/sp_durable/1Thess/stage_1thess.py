#!/usr/bin/env python3
"""Lean staging for 1 Thessalonians (T741): per-verse WEB, RP and SBLGNT text files plus a verse crosswalk.

Reads data/raw (via lean_quality_check.web_verses) and the committed greek_substrate (via greek_lib)
read-only. Writes 1Thess_web.txt, 1Thess_rp.txt, 1Thess_sbl.txt (ref<TAB>text) and verse_check.json here.
Also writes 1Thess_web_paras.txt: WEB text with paragraph (\\p) and section breaks shown, for the writer.
"""
import json, re, sys, zipfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
M8 = HERE.parents[1]
sys.path.insert(0, str(M8 / "checks")); sys.path.insert(0, str(M8 / "greek_substrate" / "tools"))
import lean_quality_check as lqc, greek_lib
problems = greek_lib.verify_staged()
problems = [p for p in problems if not re.match(r"missing (sblgnt_apparatus|swete_lxx_REFERENCE_ONLY)/", p)]  # not committed; not read here
assert not problems, problems
web = lqc.web_verses("1TH"); rp = greek_lib.load_rp()["1Thess"]; sbl = greek_lib.load_sbl()["1Thess"]
for name, d in (("web", web), ("rp", rp), ("sbl", sbl)):
    (HERE / f"1Thess_{name}.txt").write_text("".join(f"1Thess.{c}.{v}\t{t}\n" for (c, v), t in sorted(d.items())), encoding="utf-8")
keys = sorted(set(web) | set(rp) | set(sbl))
diff = [{"ref": f"1Thess.{c}.{v}", "web": (c, v) in web, "rp": (c, v) in rp, "sbl": (c, v) in sbl}
        for c, v in keys if not ((c, v) in web and (c, v) in rp and (c, v) in sbl)]
json.dump({"book": "1Thess", "web_verses": len(web), "rp_verses": len(rp), "sbl_verses": len(sbl),
           "not_in_all_three": diff}, open(HERE / "verse_check.json", "w"), indent=1)
# paragraph view of WEB
with zipfile.ZipFile(lqc.WEB_ZIP) as z:
    n = [x for x in z.namelist() if Path(x).name[3:6] == "1TH" and x.endswith(".usfm")][0]
    t = z.read(n).decode("utf-8")
t = re.sub(r"\\f .*?\\f\*", "", t, flags=re.S); t = re.sub(r"\\x .*?\\x\*", "", t, flags=re.S)
t = re.sub(r"\|[^\\]*?(?=\\)", "", t); out = []; ch = 0
for line in t.split("\n"):
    m = re.match(r"\\c (\d+)", line)
    if m: ch = int(m.group(1)); out.append(f"\n===== 1 THESSALONIANS {ch} ====="); continue
    if re.match(r"\\(p|m|pi\d?|b|q\d?|nb)\b", line): out.append("¶" if line.startswith("\\p") else "")
    if ch == 0: continue
    line = re.sub(r"^\\[a-z0-9]+\s?", "", line)
    line = re.sub(r"\\v (\d+) ", lambda mm: f"[{ch}:{mm.group(1)}] ", line)
    line = re.sub(r"\\[a-z0-9]+\*?", "", line)
    if line.strip(): out.append(" ".join(line.split()))
(HERE / "1Thess_web_paras.txt").write_text("\n".join(out) + "\n", encoding="utf-8")
print(len(web), len(rp), len(sbl), diff)
