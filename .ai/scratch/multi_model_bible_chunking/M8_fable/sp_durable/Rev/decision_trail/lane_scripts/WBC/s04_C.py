import json, os, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(SP, "Rev")
def cut(s, n=420): 
    s = s if isinstance(s, str) else json.dumps(s, ensure_ascii=False)
    return s[:n] + ("..." if len(s) > n else "")
for name, key in (("phase0_landed\\T1B\\t1_ruling_t1b.json", "writer_brief_rules"), ("phase0_landed\\T3B\\t3_ruling_t3b.json", "writer_brief_bindings"), ("phase0_landed\\FXB\\fx_ruling_fxb.json", "writer_brief_bindings")):
    v = json.load(open(os.path.join(R, name), encoding="utf-8"))[key]
    items = v if isinstance(v, list) else list(v.items())
    print("==", name, key, type(v).__name__, len(items))
    for it in items:
        s = it if isinstance(it, str) else json.dumps(it, ensure_ascii=False)
        if re.search(r"denial|no sign|conclude nothing|near side|far side|pilcrow|seven-word|ngram|repeated", s, re.I):
            print("  -", cut(s, 700))
pm = json.load(open(os.path.join(R, "pmarks_Rev.json"), encoding="utf-8"))
for v in ("Rev.16.2", "Rev.16.10", "Rev.16.11", "Rev.18.9", "Rev.18.10"):
    print(v, "in sbl_variant_sites:", v in pm["sbl_variant_sites"], "| in rp_sbl_differences:", v in pm["rp_sbl_differences"])
for v in ("Rev.18.9", "Rev.18.11", "Rev.14.13", "Rev.22.12", "Rev.1.17"):
    print(v, "in rp_paragraph_starts:", v in pm["rp_paragraph_starts"])
sbl = dict(l.split("\t", 1) for l in open(os.path.join(R, "Rev_sbl.txt"), encoding="utf-8").read().splitlines() if "\t" in l)
for v in ("Rev.16.2", "Rev.16.10", "Rev.16.11", "Rev.18.9", "Rev.18.10"):
    print(v, "sign characters in Rev_sbl.txt line:", len(re.findall(r"[\u2e00-\u2e0f]", sbl[v])))
st = open(os.path.join(R, "book_strategy_Rev.md"), encoding="utf-8").read().splitlines()
for pat in (r"1:20/2:1", r"continuous speech|No narrative verb"):
    for n, l in enumerate(st, 1):
        if re.search(pat, l): print("strategy L%d [%s]: %s" % (n, pat, cut(l, 330)))
tk = open(os.path.join(R, "tools", "TOOLKIT.md"), encoding="utf-8").read().splitlines()
for n, l in enumerate(tk, 1):
    if re.search(r"ngram|seven-word|7-word|seven word|bound form|denial", l, re.I): print("TOOLKIT L%d: %s" % (n, cut(l, 420)))
sys.path.insert(0, os.path.join(R, "tools"))
import rev_lib
print("rev_lib WJ_SPACE_VERSES:", repr(getattr(rev_lib, "WJ_SPACE_VERSES", "MISSING"))[:80])
print("rev_lib names with NGRAM/TIER/DENIAL:", [n for n in dir(rev_lib) if re.search(r"NGRAM|GRAM|TIER|DENIAL|SIGN_DEN|REPEAT", n, re.I)][:30])
