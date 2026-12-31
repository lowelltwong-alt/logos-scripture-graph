"""The reviewers' whole-part notes on W4 that name 6:1-6:17 or its rows, for PBRW4's step two (the judge has no room for the whole file; PBRW4B reads all of it)."""
import hashlib, json, re, sys
from pathlib import Path
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"); R = SP / "Rev"; H = Path(__file__).resolve().parent
src = (R / "review/makeup_W4/mk_packets.py").read_text(encoding="utf-8"); ns = {"re": re, "json": json}; exec(src[src.index("def show("):src.index("rowsof = ")], ns); show, wrap, leaves = ns["show"], ns["wrap"], ns["leaves"]; sq = lambda s: re.sub(r"\s+", " ", s).strip()
def mine(x): s = json.dumps(x, ensure_ascii=False); return bool(re.search(r"W4-00[1-6]\b|(?<!\d)6[:.](?:1?\d)\b", s))
L, need, kept, left = [], [], 0, 0
for l in ("L1", "L1F", "L2", "L2O"):
    d = json.loads((R / ("review/landed/lens_%s_W4.json" % l)).read_text(encoding="utf-8"))
    for k, v in d.items():
        if k in ("findings", "rows_checked", "tool_runs", "sources", "pins"): continue
        for x in (v if isinstance(v, list) else [v]):
            if mine(x): kept += 1; need += list(leaves(x)); L += ["", "## %s, %s" % (l, k)] + list(show(x))
            else: left += 1
t = "# The four reviewers' whole-part notes that name 6:1-6:17 or its rows\n" + "\n".join(w for x in L for w in wrap(x)) + "\n"; miss = [x for x in need if sq(x) and sq(x) not in sq(t)]; assert not miss, miss[:1]
(H / "S2_PBRW4_Q3_whole_part_notes.md").write_text(t, encoding="utf-8", newline="\n"); print("kept", kept, "left to the other judge", left, "characters", len(t), "longest line", max(map(len, t.split("\n"))))
