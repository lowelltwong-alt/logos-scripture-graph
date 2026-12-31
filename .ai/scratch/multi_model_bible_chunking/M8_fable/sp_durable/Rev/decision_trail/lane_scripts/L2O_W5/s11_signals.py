"""Read-only: per row, SBLGNT sign verses named in observed_substrate_signals and device_notes against pmarks; and ledger path lines of the brief."""
from lib_l2o import *
sig = re.compile("[⸀-⸅]")
for rid, r in rows.items():
    a, b = re.match(r"Rev\.([\d.]+)-Rev\.([\d.]+)", r["span"]).groups() if "-" in r["span"] else (r["span"][4:],) * 2
    lo, hi = tuple(map(int, a.split("."))), tuple(map(int, b.split(".")))
    sv = ["%d.%d" % k for k in sorted(wit["sbl"]) if lo <= k <= hi and sig.search(wit["sbl"][k])]
    s = json.dumps(r["observed_substrate_signals"], ensure_ascii=False)
    d = r["device_notes"]
    miss = lambda t: [v for v in sv if not re.search(r"(?<![\d.:])" + re.escape(v).replace(r"\.", "[.:]") + r"(?!\d)", t)]
    print(rid, r["span"], "signs", sv, "| not in signals:", miss(s), "| not in device_notes:", miss(d))
br = open(SP + "/Rev/review/BRIEF_L2O_W5.md", encoding="utf-8").read().splitlines()
for i, l in enumerate(br):
    if re.search(r"3974|4132|3418", l):
        print(i + 1, l[:900])
