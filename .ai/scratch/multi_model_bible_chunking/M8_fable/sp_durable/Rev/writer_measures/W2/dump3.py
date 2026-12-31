import json, sys, re
from pathlib import Path
sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
REV = SP / "Rev"
W = Path(__file__).resolve().parent
pm = json.loads((REV / "pmarks_Rev.json").read_text(encoding="utf-8"))
out = []
for k in ("rp_paragraph_note", "rp_paragraph_midverse_note", "sbl_variant_note", "rp_sbl_note", "web_paragraph_note"):
    out.append("%s: %s" % (k, json.dumps(pm.get(k), ensure_ascii=False)[:1500]))
out.append("midverse: %s" % json.dumps(pm["rp_paragraph_midverse"], ensure_ascii=False)[:800])
out.append("midverse_offsets: %s" % json.dumps(pm["rp_paragraph_midverse_offsets"], ensure_ascii=False)[:800])
out.append("midverse_without_start: %s" % pm["rp_paragraph_midverse_without_start"])
fn = pm["web_footnote_verses"]
out.append("web_footnote_verses type %s; ch2-3: %s" % (type(fn).__name__, {k: v for k, v in fn.items() if k.startswith(("Rev.2.", "Rev.3.", "Rev.1.2", "Rev.4.1"))}))
out.append("web_paragraph_midverse: %s" % json.dumps(pm["web_paragraph_midverse"], ensure_ascii=False)[:600])
inr = lambda r: r.startswith(("Rev.2.", "Rev.3."))
out.append("rp starts ch2-3: %s" % [r for r in pm["rp_paragraph_starts"] if inr(r)])
out.append("signs ch2-3: %s" % [r for r in pm["sbl_variant_sites"] if inr(r)])
out.append("diffs ch2-3: %s" % [r for r in pm["rp_sbl_differences"] if inr(r)])
out.append("web para ch2-3: %s" % [r for r in pm["web_paragraph_starts"] if inr(r)])
out.append("tally: %s" % json.dumps(pm["tally"], ensure_ascii=False)[:800])
dep = json.loads((REV / "rev_web_departures.v1.json").read_text(encoding="utf-8"))
out.append("departures keys: %s count=%s" % (list(dep.keys()), dep.get("count")))
for d in dep["departure_list"]:
    if d["ref"].startswith(("Rev.2.", "Rev.3.")):
        out.append("DEP: %s" % json.dumps(d, ensure_ascii=False))
# rulings: scan for chapter 2/3 mentions and W2
for name in ("phase0_landed/SB/strategy_ruling_sb.json", "phase0_landed/T1B/t1_ruling_t1b.json",
             "phase0_landed/T3B/t3_ruling_t3b.json", "phase0_landed/FXB/fx_ruling_fxb.json"):
    t = (REV / name).read_text(encoding="utf-8")
    hits = set()
    for m in re.finditer(r"[^\n\"]{0,160}(?:\bW2\b|P04|P10|proclamation|Rev\.[23]\.\d+|(?<![\d:.])[23]:\d{1,2}(?!\d))[^\n\"]{0,160}", t):
        hits.add(m.group(0).strip())
    out.append("== %s: %d hits" % (name, len(hits)))
    for h in sorted(hits)[:40]:
        out.append("   " + h)
web = (REV / "Rev_web_clean.txt").read_text(encoding="utf-8")
out.append("WEB wj markers: \\wj count=%d, 'wj' count=%d" % (web.count("\\wj"), len(re.findall(r"wj", web))))
(W / "dump_marks.txt").write_text("\n".join(out), encoding="utf-8")
print("ok")
