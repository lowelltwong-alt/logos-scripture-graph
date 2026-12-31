"""Lane C2 Stage A reader. Opens pinned witnesses read-only by exact path.
usage: python -B c2_read.py read C1 C2 [webchars] [grkwords]   -> per-verse incipits (R = RP verse-start pilcrow, r@n = RP mid-verse pilcrow)
       python -B c2_read.py slice Acts.C.V[-V] ...              -> full WEB + RP for short ranges (attributed)
Each read run appends a cursor record to c2_stageA_progress.jsonl (LF)."""
import sys, json, hashlib, re
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\390119292798\scratchpad\acts_p0\lane_C2"
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"

def load_greek(name):
    d = {}
    with open(SP + "\\Acts\\" + name, encoding="utf-8") as f:
        for ln in f.read().split("\n"):
            if "\t" in ln:
                r, t = ln.split("\t", 1)
                d[r] = t
    return d

def load_web():
    d, order, ch, cur = {}, [], None, None
    with open(SP + r"\Acts\Acts_web_clean.txt", encoding="utf-8") as f:
        for ln in f.read().split("\n"):
            m = re.match(r"^===== ACTS (\d+) =====$", ln)
            if m:
                ch = int(m.group(1)); cur = None; continue
            m = re.match(r"^\[v\] (\d+) ?(.*)$", ln)
            if m:
                cur = "Acts.%d.%s" % (ch, m.group(1)); d[cur] = m.group(2); order.append(cur); continue
            if ln.strip() in ("", "\u00b6"):
                continue
            if cur:
                d[cur] += " " + ln.strip()
    return d, order

rp = load_greek("Acts_rp.txt"); sbl = load_greek("Acts_sbl.txt"); web, order = load_web()
pm = json.load(open(SP + r"\Acts\pmarks_Acts.json", encoding="utf-8"))
rps = set(pm["rp_paragraph_starts"]); rpm = pm["rp_paragraph_midverse"]

def cv(r):
    _, c, v = r.split("."); return int(c), int(v)

mode = sys.argv[1]
if mode == "read":
    c1, c2 = int(sys.argv[2]), int(sys.argv[3])
    wc = int(sys.argv[4]) if len(sys.argv) > 4 else 95
    gw = int(sys.argv[5]) if len(sys.argv) > 5 else 3
    dest = sys.argv[6] if len(sys.argv) > 6 else None
    buf = []
    n = 0
    for r in order:
        c, v = cv(r)
        if not (c1 <= c <= c2):
            continue
        if v == 1:
            buf.append("--- ch %d" % c)
        mk = ("R" if r in rps else " ") + ("r@%d" % rpm[r] if r in rpm else "")
        g = " ".join(rp.get(r, "").split()[:gw])
        w = web[r].replace("|q1 ", "").replace("|q2 ", "")
        w = w if len(w) <= wc else w[:wc] + "~"
        buf.append("%d:%d %s|%s| %s" % (c, v, mk, g, w)); n += 1
    if dest:
        with open(OUT + "\\" + dest, "w", encoding="utf-8", newline="\n") as f:
            f.write("\n".join(buf) + "\n")
        print("wrote", dest, "verses", n, "lines", len(buf))
    else:
        print("\n".join(buf))
    rec = {"execution": "acts_strategy_check_c2_a1#e1", "unit": "stageA_read_ch%d-%d" % (c1, c2), "verses_read": n,
           "next_cursor": "Acts.%d.1" % (c2 + 1) if c2 < 28 else "stageA_synthesis"}
    with open(OUT + r"\c2_stageA_progress.jsonl", "a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps(rec) + "\n")
elif mode == "slice":
    for spec in sys.argv[2:]:
        m = re.match(r"^Acts\.(\d+)\.(\d+)(?:-(\d+))?$", spec)
        c, a = int(m.group(1)), int(m.group(2)); b = int(m.group(3) or a)
        for v in range(a, b + 1):
            r = "Acts.%d.%d" % (c, v)
            print("%d:%d WEB: %s" % (c, v, web.get(r, "(none)")))
            print("    RP: %s%s" % (rp.get(r, "(none)"), "  [RP pilcrow at start]" if r in rps else ""))
            if "-s" in sys.argv[2:3] or True:
                print("    SBL: %s" % sbl.get(r, "(none)"))
elif mode == "find":  # count a Greek/English string per verse (bounded output)
    pat = sys.argv[2]; src = {"rp": rp, "web": web}[sys.argv[3]]
    hits = [r for r in order if pat in src.get(r, "")]
    print(len(hits), " ".join(h[5:] for h in hits[:60]))
