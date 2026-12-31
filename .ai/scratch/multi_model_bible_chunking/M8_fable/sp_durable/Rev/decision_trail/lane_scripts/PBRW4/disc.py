import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = SP + "\\Rev\\"
def short(o, n=160):
    s = json.dumps(o, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...(%d)" % len(s)
for fn in ("Rev_rp.txt", "Rev_sbl.txt", "Rev_web_clean.txt"):
    L = open(R + fn, encoding="utf-8").read().split("\n")
    print(fn, len(L), repr(L[0][:90]), "|", repr(L[100][:60]))
for fn in ("pmarks_Rev.json", "rev_device_inventory.json", "rev_web_departures.v1.json", "strategy_plan_Rev.json"):
    d = json.load(open(R + fn, encoding="utf-8"))
    print("==", fn, type(d).__name__)
    if isinstance(d, dict):
        for k, v in d.items():
            print("  ", k, type(v).__name__, len(v) if hasattr(v, "__len__") else "", short(v, 140))
for part in ("W4",):
    with open(R + "review\\extracts\\%s_word_study.v1.jsonl" % part, encoding="utf-8") as f:
        n = 0
        kinds = {}
        for line in f:
            n += 1
            o = json.loads(line)
            if n == 1:
                print("HEADER keys", list(o.keys()), short({k: v for k, v in o.items() if not isinstance(v, (list, dict))}, 400))
                continue
            k = o.get("kind") or o.get("type") or ("word" if "token" in o or "surface" in o else "other")
            if k not in kinds:
                kinds[k] = 0
                print("FIRST of", k, "keys", list(o.keys()))
                print("   ", short(o, 900))
            kinds[k] += 1
        print("lines", n, kinds)
for fn, key in (("phase0_landed\\T1B\\t1_ruling_t1b.json", "writer_brief_rules"), ("phase0_landed\\T3B\\t3_ruling_t3b.json", "writer_brief_bindings"), ("phase0_landed\\FXB\\fx_ruling_fxb.json", "writer_brief_bindings")):
    d = json.load(open(R + fn, encoding="utf-8"))[key]
    print("==", fn, key, type(d).__name__, len(d))
    for x in (d if isinstance(d, list) else list(d.items())):
        print("  -", short(x, 420))
T = open(R + "tools\\TOOLKIT.md", encoding="utf-8").read().split("\n")
for i, l in enumerate(T):
    if re.search(r"stand behind|manuscripts|near side|onset:near", l):
        print("TOOLKIT", i + 1, l[:420])
S = open(R + "book_strategy_Rev.md", encoding="utf-8").read().split("\n")
for i, l in enumerate(S):
    if l.startswith("## ") or re.search(r"near side|8:1|8:5|7:8/7:9|7:12/7:13|one-verse", l):
        print("STRAT", i + 1, l[:600])
