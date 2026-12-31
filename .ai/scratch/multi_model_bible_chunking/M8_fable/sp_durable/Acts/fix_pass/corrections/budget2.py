"""What is left to spend for Acts, from measured figures. usage: budget2.py ASK_DIR"""
import sys
from pathlib import Path
close = dict(K4=98308, K6=153712, K17=147258, K19=144673, K21=144415, K22=158138, K23=156605, K25=156828, K26=153462, K27=154726, K30=150902, K31=145263, K32=159223)
cap, used = 67523253, 66748575; left = cap - used; k33 = 1101704; prose, find = 1000000, 1200000
A = Path(sys.argv[1]); ask = {k: round(len((A / ("ask_%s.txt" % k)).read_text(encoding="utf-8")) / 2.0) for k in close}
two = sum(2 * c + ask[k] + 1500 for k, c in close.items())
for name, f in (("two replies each", two), ("Matthew average", 13 * 166690)):
    t = k33 + f + prose + find; print(name, "| follow-ups", f, "| total", t, "| +25%", round(t * 1.25), "| short", round(t * 1.25) - left, "| short after 2.2M", round(t * 1.25) - left - 2200000)
print("left", left, "| ask chars", {k: v * 2 for k, v in ask.items()}, "| over 165000 while reading:", [k for k in close if close[k] + ask[k] + 1000 > 165000])
print("K33 +25%", round(k33 * 1.25), "short", round(k33 * 1.25) - left, "| Matthew per reply", 1666901 / 20)
