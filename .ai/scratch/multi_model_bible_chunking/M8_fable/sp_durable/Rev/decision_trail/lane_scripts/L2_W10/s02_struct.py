# L2 W10 lane: structure and W10-range content of the pinned JSON inputs. Read-only on SP; prints a bounded summary.
import json, re, collections

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = re.compile(r"Rev\.(21|22)\.\d+")

def shape(v, d=0, maxd=2):
    if isinstance(v, dict):
        ks = list(v.keys())
        if d >= maxd or len(ks) > 16:
            return "dict(%d) keys~%s" % (len(ks), ks[:5])
        return {k: shape(v[k], d + 1, maxd) for k in ks}
    if isinstance(v, list):
        return "list(%d) of %s" % (len(v), shape(v[0], d + 1, maxd) if v else "-")
    if isinstance(v, str):
        return "str(%d)" % len(v) if len(v) > 60 else v
    return v

def J(x, n=100000):
    s = json.dumps(x, ensure_ascii=False)
    return s if len(s) <= n else s[:n] + "...[+%d]" % (len(s) - n)

def load(rel):
    with open(SP + rel, encoding="utf-8") as f:
        return json.load(f)

def filt(v):
    # keep only the elements / entries that name a chapter 21 or 22 ref
    if isinstance(v, list):
        return [e for e in v if R.search(json.dumps(e, ensure_ascii=False))]
    if isinstance(v, dict):
        out = {}
        for k, e in v.items():
            if R.search(k) or k in ("21", "22"):
                out[k] = e
            elif isinstance(e, (list, dict)):
                sub = filt(e)
                if sub:
                    out[k] = sub
            elif isinstance(e, str) and R.search(e) and len(e) < 400:
                out[k] = e
        return out
    return v

print("=== pmarks_Rev.json")
pm = load(r"\Rev\pmarks_Rev.json")
for k, v in pm.items():
    print(" KEY", k, "::", J(shape(v), 300))
print(" FILTERED ch21-22:")
for k, v in pm.items():
    if isinstance(v, (list, dict)):
        s = filt(v)
        if s:
            print("  ", k, "=>", J(s, 2500))

print("=== rev_web_departures.v1.json")
dp = load(r"\Rev\rev_web_departures.v1.json")
print(" tier:", dp["provenance_tier"], "count", dp["count"])
for e in dp["departure_list"]:
    print("  ", J(e, 700))
print(" note:", dp["departure_list_note"])
print(" routed:", J(dp["routed_to_end_review"], 900))

print("=== rev_device_inventory.json")
dv = load(r"\Rev\rev_device_inventory.json")
for k, v in dv.items():
    print(" KEY", k, "::", J(shape(v), 260))
print(" FILTERED ch21-22:")
for k, v in dv.items():
    if isinstance(v, (list, dict)):
        s = filt(v)
        if s:
            print("  ", k, "=>", J(s, 3000))

print("=== strategy_plan_Rev.json")
sp = load(r"\Rev\strategy_plan_Rev.json")
print(" parts W10:", J([p for p in sp["parts"] if "W10" in json.dumps(p)], 800))
print(" parents:", J([p for p in sp["parents"] if R.search(json.dumps(p))], 1500))
print(" cal_no_onset rule:", sp["cal_no_onset"]["rule"])
print(" cal_no_onset ch21-22:", [x for x in sp["cal_no_onset"]["verses_web"] if x.startswith(("21:", "22:"))], "sample", sp["cal_no_onset"]["verses_web"][:3])
print(" device_review_items:", J(sp["device_review_items"], 1800))
print(" zone_dispositions:", J(sp["zone_dispositions"], 900))
print(" for_fable_end_review (21/22):", J([x for x in sp["for_fable_end_review"] if re.search(r"\b2[12][:.]\d", json.dumps(x))], 3000))

print("=== web_greek_offset_map.json")
om = load(r"\Rev\web_greek_offset_map.json")
print(" zones:", J(om["zones"], 700), "| ch21:", J(om["per_chapter"].get("21")), "| ch22:", J(om["per_chapter"].get("22")))
print(" obligation:", om["obligation_on_consumers"])
vi = load(r"\Rev\verse_inventory.json")
print(" verse_inventory ch21,22:", vi["chapters"].get("21"), vi["chapters"].get("22"), "total", vi["total_verses"])

for rel, key in ((r"\Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"),
                 (r"\Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"),
                 (r"\Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")):
    v = load(rel)[key]
    print("===", rel.split("\\")[-1], key, type(v).__name__, len(v))
    if isinstance(v, list):
        for i, e in enumerate(v):
            print("  [%d] %s" % (i, J(e, 900)))
    else:
        print("  ", J(v, 5000))

print("=== W10_word_study extract")
kinds = collections.Counter()
n = 0
first = {}
with open(SP + r"\Rev\review\extracts\W10_word_study.v1.jsonl", encoding="utf-8") as f:
    for line in f:
        if not line.strip():
            continue
        o = json.loads(line)
        n += 1
        if n == 1:
            print(" header keys:", list(o.keys()))
            print(" header:", J({k: (v if not isinstance(v, (list, dict)) else shape(v, 0, 1)) for k, v in o.items()}, 2500))
            continue
        kind = o.get("kind") or o.get("row_type") or o.get("type") or ("word" if "id" in o else "lemma" if "key" in o else "?")
        kinds[kind] += 1
        if kind not in first:
            first[kind] = o
print(" lines", n, "kinds", dict(kinds))
for k, o in first.items():
    print(" FIRST of", k, "keys", list(o.keys()))
    print("   ", J({kk: (vv if not isinstance(vv, (list, dict)) else shape(vv, 0, 2)) for kk, vv in o.items()}, 2600))
