import json, re, sys
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable\Rev"
W = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WBQ1\work"
def flat(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for k, v in o.items():
            for s in flat(v):
                yield "%s: %s" % (k, s) if isinstance(v, str) else s
    elif isinstance(o, list):
        for v in o:
            yield from flat(v)
for name, key in (("phase0_landed\\FXB\\fx_ruling_fxb.json", "writer_brief_bindings"),
                  ("phase0_landed\\T3B\\t3_ruling_t3b.json", "writer_brief_bindings"),
                  ("phase0_landed\\T1B\\t1_ruling_t1b.json", "writer_brief_rules")):
    d = json.load(open(SP + "\\" + name, encoding="utf-8"))[key]
    items = list(flat(d))
    print("==", name.split("\\")[-1], key, "items", len(items))
    for i, s in enumerate(items):
        if re.search(sys.argv[1], s):
            print("  [%d] %s" % (i, s[:1500]))
print("== strategy lines")
for n, ln in enumerate(open(SP + "\\book_strategy_Rev.md", encoding="utf-8", newline="\n").read().split("\n"), 1):
    if re.search(sys.argv[2], ln):
        i = re.search(sys.argv[2], ln).start()
        print("  L%d: %s" % (n, ln[max(0, i - 500): i + 500]))
def load(fn):
    d = {}
    for ln in open(SP + "\\" + fn, encoding="utf-8", newline="\n").read().split("\n"):
        if "\t" in ln:
            a, b = ln.split("\t", 1); d[a] = b
    return d
RP, SBL = load("Rev_rp.txt"), load("Rev_sbl.txt")
stem = RP["Rev.13.2"].split("ὁ ", 1)[1][:4] if False else None
# dragon noun: take the word after the article in rp 12.13 head, copied not typed
w = RP["Rev.12.13"].split()[4]
stem = w[:5]
print("== noun copied from rp 12:13 word 4:", w, "stem", stem)
for wit, d in (("rp", RP), ("sbl", SBL)):
    hits = [k for k in d if k.startswith(("Rev.12.", "Rev.13.")) and stem in d[k]]
    print(wit, "verses with stem in ch 12-13:", " ".join(h.replace("Rev.", "") for h in hits))
print("rp 13.1:", RP["Rev.13.1"][:110])
print("sbl 12.18:", SBL.get("Rev.12.18"))
print("sbl 13.1:", SBL["Rev.13.1"][:70])
print("rp 13.2 tail:", RP["Rev.13.2"][-110:])
print("rp 13.4 head:", RP["Rev.13.4"][:110])
print("sbl 13.4 head:", SBL["Rev.13.4"][:110])
for f in ("draft_W6_rows.jsonl",):
    for ln in open(W + "\\" + f, encoding="utf-8", newline="\n").read().split("\n"):
        if ln.strip():
            r = json.loads(ln)
            if r["decision_id"] in ("W6-004", "W6-005"):
                blob = json.dumps(r, ensure_ascii=False)
                print(r["decision_id"], "mentions 13:2:", blob.count("13:2"), "13:4:", blob.count("13:4"),
                      "stem count:", blob.count(stem), "'subject':", blob.count("subject"))
                for e in r["boundary_evidence_refs"]:
                    if "12.18" in e:
                        print("   ref:", e[:140])
