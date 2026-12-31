import sys, re, unicodedata, json
sys.path.insert(0, "C:/wt/logos-t423-m8-fable/.ai/scratch/multi_model_bible_chunking/M8_fable/sp_durable/Acts/tools")
import acts_lib

def norm(s):
    s = unicodedata.normalize("NFD", s.casefold().replace("ς", "σ"))
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^\w\s]", " ", s, flags=re.U)
    return " " + " ".join(s.split()) + " "

mode = sys.argv[1]
if mode == "find":
    wit = sys.argv[2]
    w = acts_lib.load_witnesses() if wit != "web" else None
    texts = w[wit] if w else acts_lib.load_web_clean()
    for ph in sys.argv[3:]:
        whole = not ph.startswith("~")
        p = norm(ph.lstrip("~"))
        if not whole:
            p = p.rstrip()
        hits = [k for k in sorted(texts) if p in norm(texts[k])]
        print(f"{wit} «{ph}»: {len(hits)} verses: " + " ".join(f"{c}:{v}" for c, v in hits))
elif mode == "pm":
    pm = acts_lib.load_pmarks()
    if len(sys.argv) == 2:
        for k, v in pm.items():
            print(k, type(v).__name__, (len(v) if hasattr(v, "__len__") else v))
    else:
        key = sys.argv[2]
        v = pm[key]
        lo, hi = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1, 10)
        def ok(r):
            m = re.match(r"(?:Acts\.)?(\d+)[.:](\d+)", str(r))
            return bool(m) and lo <= int(m.group(1)) <= hi
        if isinstance(v, dict):
            print({k: x for k, x in v.items() if ok(k)} or list(v)[:8])
        else:
            print([x for x in v if ok(x if not isinstance(x, dict) else x.get("ref", ""))] or v[:5])
elif mode == "v":
    w = acts_lib.load_witnesses(); web = acts_lib.load_web_clean()
    for r in sys.argv[2:]:
        c, v = map(int, r.split(":"))
        for n, t in (("rp", w["rp"]), ("sbl", w["sbl"]), ("web", web)):
            print(r, n, t.get((c, v)))
