"""Build the bare text of Mark for one reader who divides the book without seeing any division: RP, SBLGNT and WEB, verse by verse. Ported from Hebrews by b1/port.py.
Taken out: every paragraph sign, the poetry layout and the chapter headings and footnote marks of the WEB file, SBLGNT's critical signs and double brackets, the WEB's repeated opening marks, and every capital letter of both Greek editions (in SBLGNT 136 verses open with one, and 110 of our 121 passages open at such a verse). Verses are numbered 1 to 678, because a chapter number would show a break wherever a chapter begins at one of ours.
The files are cut by size. Every file begins and ends at least 3 verses from any break of ours, and repeats the last verses of the file before it. The words and the punctuation are those of the filed texts; that is checked here.
usage: mk_blind_texts.py MARK_FOLDER OUT_IN_FOLDER MAP.json [FILES]"""
import hashlib, json, re, sys, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); H, O, MP = (Path(x) for x in sys.argv[1:4]); N = int(sys.argv[4]) if len(sys.argv) > 4 else 12; rd = lambda p: (H / p).read_bytes().decode("utf-8"); sha = lambda b: hashlib.sha256(b).hexdigest()
G = {k: {l.split("\t", 1)[0][5:].replace(".", ":"): l.split("\t", 1)[1] for l in rd(f).split("\n") if l.startswith("Mark.")} for k, f in (("RP", "Mark_rp.txt"), ("SBLGNT", "Mark_sbl.txt"))}; V = list(G["RP"]); assert len(V) == 678 and set(G["SBLGNT"]) <= set(V)
ch, cur, W = 0, None, {}
for l in rd("Mark_web_clean.txt").split("\n"):
    m = re.match(r"=+ MARK (\d+) =+$", l)
    if m: ch, cur = int(m.group(1)), None; continue
    l = l.replace("¶", " ").replace("[fn]", ""); m = re.match(r"\s*\[v\] (\d+)(.*)", l)
    if m: cur = "%d:%s" % (ch, m.group(1)); W[cur] = m.group(2)
    elif l.strip(): assert cur, l; W[cur] += " " + re.sub(r"^\s*\|\w+\s?", "", l)
assert list(W) == V; one = lambda s: re.sub(r"\s+", " ", s).strip(); W = {k: one(re.sub(r"\|\w+\s", " ", v)) for k, v in W.items()}
# the WEB repeats its opening mark at a new paragraph inside a running speech, which shows its paragraphs: those repeats come out. A mark inside a single-quoted saying opens a speech of its own and stays.
def unrepeat(W):
    out, gone, st = {}, [], []
    for v, x in W.items():
        y = ""
        for i, ch in enumerate(x):
            if ch in "“‘":
                if ch in st and st[-1] == ch: gone.append(v); assert ch == "“", (v, x); continue
                st.append(ch)
            elif ch == "”": assert st and st[-1] == "“", (v, x); st.pop()
            elif ch == "’" and st and st[-1] == "‘" and not (x[i + 1:i + 2].isalpha()): st.pop()
            y += ch
        out[v] = y
    assert not st, st; return out, gone
FULL = W; W, GONE = unrepeat(W); KEEP = "--keep-letters-and-marks" in sys.argv; W = FULL if KEEP else W   # the second form is made only to compare the two
low = lambda s: one((re.sub("[⸀⸁⸂⸃⸄⸅⟦⟧]", "", s) if KEEP else re.sub("[⸀⸁⸂⸃⸄⸅⟦⟧]", "", s).lower())); T = {v: {"RP": low(G["RP"][v]), "SBLGNT": low(G["SBLGNT"][v]) if v in G["SBLGNT"] else "(this edition does not print the verse)", "WEB": W[v]} for v in V}
bad = set() if KEEP else {c for v in V for k in ("RP", "SBLGNT") for c in T[v][k] if c.isupper()} | {c for v in V for c in T[v]["WEB"] if c in "¶|[]="}; assert not bad, bad
rows = [json.loads(x) for x in rd("review/r1/fix_out_v2/rows_fixed.jsonl").split("\n") if x]; at = {v: i for i, v in enumerate(V)}; BR = [at[r["span"].split("-")[0][5:].replace(".", ":")] for r in rows][1:]   # a break stands before verse index b
free = lambda i: all(abs(i - b) >= 3 for b in BR); block = lambda i: "## %d\nRP: %s\nSBLGNT: %s\nWEB: %s\n" % (i + 1, T[V[i]]["RP"], T[V[i]]["SBLGNT"], T[V[i]]["WEB"]); size = [len(block(i).encode()) for i in range(678)]; tot = sum(size)
ends, s = [], 0
for i in range(678):
    s += size[i]
    if len(ends) < N - 1 and s >= tot * (len(ends) + 1) / N: ends.append(min((j for j in range(1, 677) if free(j)), key=lambda j: abs(j - i - 1)))
starts = [0] + [max(j for j in range(1, e - 4) if free(j)) for e in ends]; ends.append(678); O.mkdir(parents=True, exist_ok=True); M = []
for n, (a, e) in enumerate(zip(starts, ends), 1):
    b = ("# Bare text %d of %d: verses %d to %d\n\n" % (n, N, a + 1, e) + "\n".join(block(i) for i in range(a, e))).encode("utf-8"); assert b"\r" not in b; (O / ("T%02d.md" % n)).write_bytes(b); M.append({"file": "T%02d.md" % n, "from": a + 1, "to": e, "bytes": len(b), "characters": len(b.decode()), "sha256": sha(b), "verses_from_our_nearest_break": [None if a == 0 else min(abs(a - x) for x in BR), None if e == 678 else min(abs(e - x) for x in BR)]})
# fidelity: nothing but the listed marks was taken out
strip = lambda s: re.sub(r"\s+", "", s); src = strip(re.sub(r"(?m)^=+ MARK \d+ =+$|\[v\] \d+|\[fn\]|\|\w+(?=\s)|¶", " ", rd("Mark_web_clean.txt"))); assert strip("".join(FULL[v] for v in V)) == src and (KEEP or all(T[v]["WEB"].replace("“", "") == FULL[v].replace("“", "") for v in V) and sum(FULL[v].count("“") - T[v]["WEB"].count("“") for v in V) == len(GONE)), "WEB differs"
for k in () if KEEP else ("RP", "SBLGNT"): assert strip("".join(T[v][k] for v in V if v in G[k])) == strip(re.sub("[⸀⸁⸂⸃⸄⸅⟦⟧]", "", "".join(G[k][v] for v in V if v in G[k])).lower()), k
MP.write_bytes((json.dumps({"schema": "m8_mark_blind_text_map.v1", "note": "Never shown to the reader: verse numbers to references, and how far each file's ends stand from our breaks.", "made_from": {f: sha((H / f).read_bytes()) for f in ("Mark_rp.txt", "Mark_sbl.txt", "Mark_web_clean.txt", "review/r1/fix_out_v2/rows_fixed.jsonl")}, "repeated_opening_marks_left_out_of_the_WEB": GONE, "files": M, "verse": {str(i + 1): v for i, v in enumerate(V)}}, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(json.dumps(M, indent=0)); print("total bytes", sum(x["bytes"] for x in M), "characters", sum(x["characters"] for x in M), "without the repeats", tot)
