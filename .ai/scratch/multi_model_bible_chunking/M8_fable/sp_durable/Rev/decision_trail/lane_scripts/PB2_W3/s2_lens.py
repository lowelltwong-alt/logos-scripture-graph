# PB2 W3: structure of the lens deliverables and the round-1 ruling; writes compact text dumps to work.
import json, os, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_PB2_W3\work"
L = os.path.join(SP, r"Rev\review\landed")
mode = sys.argv[1]
def sz(v): return len(json.dumps(v, ensure_ascii=False).encode("utf-8"))
def dump(v, ind=0, out=None):
    pad = " " * ind
    if isinstance(v, dict):
        for k, x in v.items():
            if isinstance(x, (dict, list)) and x:
                out.append("%s%s:" % (pad, k)); dump(x, ind + 1, out)
            else:
                out.append("%s%s: %s" % (pad, k, x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)))
    elif isinstance(v, list):
        for i, x in enumerate(v):
            if isinstance(x, (dict, list)):
                out.append("%s- [%d]" % (pad, i)); dump(x, ind + 1, out)
            else:
                out.append("%s- %s" % (pad, x))
if mode == "struct":
    for n in ("lens_L1_W3.json", "lens_L1F_W3.json", "lens_L2_W3.json", "lens_L2O_W3.json", "ruling_PB_W3.json"):
        d = json.load(open(os.path.join(L, n), encoding="utf-8"))
        print("==", n)
        for k, v in d.items():
            extra = ""
            if isinstance(v, list): extra = " list %d" % len(v)
            if isinstance(v, str) and len(v) < 120: extra = " = " + v
            if isinstance(v, dict) and sz(v) < 300: extra = " = " + json.dumps(v, ensure_ascii=False)
            print("  %s (%d)%s" % (k, sz(v), extra))
        if "layer_recheck" in d and isinstance(d["layer_recheck"], list):
            from collections import Counter
            lr = d["layer_recheck"]
            print("  layer_recheck keys:", sorted(lr[0].keys()))
            for key in ("verdict", "result", "status"):
                if key in lr[0]: print("  ", key, Counter(x.get(key) for x in lr))
else:
    # text dump: mode = file name, argv[2] = comma list of keys to SKIP (printed as counts)
    n = mode; skip = set(sys.argv[2].split(",")) if len(sys.argv) > 2 and sys.argv[2] else set()
    d = json.load(open(os.path.join(L, n), encoding="utf-8"))
    out = []
    for k, v in d.items():
        if k in skip:
            out.append("%s: [skipped here, %d bytes]" % (k, sz(v))); continue
        if isinstance(v, (dict, list)) and v:
            out.append("%s:" % k); dump(v, 1, out)
        else:
            out.append("%s: %s" % (k, v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)))
    p = os.path.join(W, n.replace(".json", "") + "_dump.txt")
    open(p, "wb").write("\n".join(out).encode("utf-8"))
    print(p, len("\n".join(out).encode("utf-8")))
