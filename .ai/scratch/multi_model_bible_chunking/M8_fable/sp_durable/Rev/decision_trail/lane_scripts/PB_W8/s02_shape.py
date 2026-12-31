# -*- coding: utf-8 -*-
# PB W8: shapes of the lens deliverables and rows; render each lens into a wrapped text file under work\.
import json, sys, textwrap

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB_W8"
LENS = ["L1", "L1F", "L2", "L2O"]

def shape(v, depth=0):
    if isinstance(v, dict):
        return "{" + ", ".join("%s:%s" % (k, shape(x, depth + 1) if depth < 1 else type(x).__name__) for k, x in v.items()) + "}"
    if isinstance(v, list):
        return "[%d x %s]" % (len(v), shape(v[0], depth + 1) if v else "")
    if isinstance(v, str):
        return "str%d" % len(v)
    return repr(v)

def render(v, ind=0, out=None):
    pad = "  " * ind
    if isinstance(v, dict):
        for k, x in v.items():
            if isinstance(x, (dict, list)) and x:
                out.append(pad + k + ":")
                render(x, ind + 1, out)
            else:
                s = x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)
                for i, line in enumerate(textwrap.wrap(k + ": " + s, 230) or [k + ":"]):
                    out.append(pad + ("" if i == 0 else "  ") + line)
    elif isinstance(v, list):
        for n, x in enumerate(v):
            if isinstance(x, (dict, list)):
                out.append(pad + "- [%d]" % n)
                render(x, ind + 1, out)
            else:
                s = x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)
                for i, line in enumerate(textwrap.wrap("- " + s, 230) or ["-"]):
                    out.append(pad + ("" if i == 0 else "  ") + line)

mode = sys.argv[1]
if mode == "shape":
    for L in LENS:
        p = SP + r"\Rev\review\landed\lens_%s_W8.json" % L
        raw = open(p, "rb").read()
        d = json.loads(raw.decode("utf-8"))
        print("=== %s bytes=%d newlines=%d" % (L, len(raw), raw.count(b"\n")))
        for k, v in d.items():
            print("  ", k, "=>", shape(v)[:420])
    rows = [json.loads(l) for l in open(OUT + r"\work\W8_rows.jsonl", "r", encoding="utf-8", newline="\n").read().split("\n") if l.strip()]
    for r in rows:
        print(r["decision_id"], r["writer_decision_id"], r["span"], r["unit_type"], r["confidence"], r["parent_collection"][:60])
    a = open(SP + r"\Rev\review\apply_part_ruling.py", "rb").read()
    print("applier bytes=%d lines=%d" % (len(a), a.count(b"\n")))
elif mode == "render":
    for L in LENS:
        p = SP + r"\Rev\review\landed\lens_%s_W8.json" % L
        d = json.loads(open(p, "rb").read().decode("utf-8"))
        out = []
        render(d, 0, out)
        txt = "\n".join(out) + "\n"
        with open(OUT + r"\work\view_%s.txt" % L, "w", encoding="utf-8", newline="\n") as f:
            f.write(txt)
        print(L, "lines", len(out), "chars", len(txt))
    rows = [json.loads(l) for l in open(OUT + r"\work\W8_rows.jsonl", "r", encoding="utf-8", newline="\n").read().split("\n") if l.strip()]
    out = []
    for r in rows:
        out.append("##### " + r["decision_id"] + " " + r["span"])
        render(r, 0, out)
    txt = "\n".join(out) + "\n"
    with open(OUT + r"\work\view_rows.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(txt)
    print("rows lines", len(out), "chars", len(txt))
