"""Probe Acts_web_clean.txt format (mirror copy): first lines, empty markers, mid-verse paragraph verses,
SBLGNT critical-sign verses, RP mid-verse pilcrow keys. Small output by construction."""
import json, sys
MIR = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_T2\mirror\M8\sp_durable\Acts"
lines = open(MIR + r"\Acts_web_clean.txt", encoding="utf-8").read().split("\n")
print("first:", [l[:60] for l in lines[:6]])
ch = None
cur = None
prev_para = False
mid_para = []
inside_para_short = []
for i, l in enumerate(lines):
    if l.startswith("===== ACTS "):
        ch = int(l.split()[2]); continue
    if l.startswith("[v] "):
        n = l[4:].split(" ", 1)[0]
        cur = (ch, int(n))
        if "[fn]" in l and len(l) < 20:
            print("marker line", i + 1, repr(l))
        txt = l[4 + len(n) + 1:]
        if not prev_para and 60 < len(txt) < 120 and not any(q in txt for q in "“”‘’\"'[|"):
            inside_para_short.append((cur, txt))
        prev_para = False
    elif l == "¶" or l.startswith("¶"):
        if l.startswith("¶ ") and cur:
            mid_para.append((cur, i + 1, l[:70]))
        prev_para = True
print("mid-verse paragraph continuations:", len(mid_para), mid_para[:8])
print("inside-paragraph short verses:", len(inside_para_short), inside_para_short[:6])
sbl = {}
for l in open(MIR + r"\Acts_sbl.txt", encoding="utf-8").read().split("\n"):
    if "\t" in l:
        r, t = l.split("\t", 1)
        if any(s in t for s in "\u2e00\u2e01\u2e02\u2e03"):
            sbl[r] = len(t)
print("sbl sign verses:", len(sbl), sorted(sbl.items(), key=lambda x: x[1])[:5])
pm = json.load(open(MIR + r"\pmarks_Acts.json", encoding="utf-8"))
print("pmarks keys:", list(pm.keys())[:30] if isinstance(pm, dict) else type(pm))
