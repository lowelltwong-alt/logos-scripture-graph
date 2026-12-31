import json, re
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L2_W1\work"
def W(name, text):
    open(OUT + "\\" + name, "w", encoding="utf-8", newline="\n").write(text)
    print(name, len(text))
rows = [json.loads(l) for l in open(OUT + r"\W1_rows.jsonl", encoding="utf-8") if l.strip()]
skip = {"book","model_id","non_authorizing","review_status","writer_part","writer_attempt_id","language","wj_or_red_letter_considered","frontier_flag_considered"}
o = []
for r in rows:
    o.append("=" * 20 + " " + r["decision_id"])
    for k, v in r.items():
        if k in skip: continue
        if isinstance(v, list):
            o.append("## " + k)
            for i, x in enumerate(v): o.append("  [%d] %s" % (i, x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)))
        else:
            o.append("## %s: %s" % (k, v))
W("rows_dump.txt", "\n".join(o) + "\n")
# witnesses
o = []
want = ["Rev.1.%d" % i for i in range(1, 21)] + ["Rev.2.1"]
for fn in ("Rev_rp.txt", "Rev_sbl.txt", "Rev_web_clean.txt"):
    o.append("#### " + fn)
    for line in open(SP + "\\Rev\\" + fn, encoding="utf-8"):
        ref = line.split("\t", 1)[0]
        if ref in want: o.append(line.rstrip("\n"))
W("witness_dump.txt", "\n".join(o) + "\n")
# json structures
def shape(x, d=0, mx=3):
    if isinstance(x, dict):
        if d >= mx: return "{%d keys}" % len(x)
        return {k: shape(v, d + 1, mx) for k, v in list(x.items())[:40]}
    if isinstance(x, list):
        return ["len=%d" % len(x)] + ([shape(x[0], d + 1, mx)] if x else [])
    s = repr(x)
    return s[:80]
o = []
def hits(x, path, acc):
    # collect leaves/elements mentioning chapter 1 or 2:1
    if isinstance(x, dict):
        for k, v in x.items():
            if re.search(r"(^|[^0-9.])(Rev\.)?1[.:]\d+$", str(k)) or str(k) in ("Rev.2.1",):
                acc.append((path + "/" + str(k), v))
            else:
                hits(v, path + "/" + str(k), acc)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            s = json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else v
            if isinstance(v, (dict, list)) and len(s) > 600:
                hits(v, path + "[%d]" % i, acc)
            elif re.search(r"Rev\.1\.\d+\b|Rev\.2\.1\b|(?<![0-9:.])1:\d+\b|(?<![0-9:.])2:1\b", s):
                acc.append((path + "[%d]" % i, v))
    else:
        s = str(x)
        if re.search(r"Rev\.1\.\d+\b|Rev\.2\.1\b", s) and len(s) < 600:
            acc.append((path, x))
for fn in ("pmarks_Rev.json", "rev_web_departures.v1.json", "rev_device_inventory.json", "web_greek_offset_map.json", "strategy_plan_Rev.json"):
    j = json.load(open(SP + "\\Rev\\" + fn, encoding="utf-8"))
    o.append("#### " + fn + " SHAPE")
    o.append(json.dumps(shape(j), ensure_ascii=False)[:2500])
    acc = []; hits(j, "", acc)
    o.append("#### " + fn + " HITS %d" % len(acc))
    for p, v in acc[:120]:
        o.append("  " + p + " = " + json.dumps(v, ensure_ascii=False)[:500])
W("json_dump.txt", "\n".join(o) + "\n")
o = []
for fn, key in ((r"phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"), (r"phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"), (r"phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")):
    j = json.load(open(SP + "\\Rev\\" + fn, encoding="utf-8"))
    o.append("#### " + fn)
    o.append(json.dumps(j[key], ensure_ascii=False, indent=1))
W("rulings_dump.txt", "\n".join(o) + "\n")
# extract structure
n = 0; kinds = {}; o = []
with open(SP + r"\Rev\review\extracts\W1_word_study.v1.jsonl", encoding="utf-8") as f:
    for line in f:
        ob = json.loads(line); n += 1
        if n == 1:
            o.append("HEADER " + json.dumps(shape(ob, 0, 2), ensure_ascii=False)[:3000]); continue
        kk = (ob.get("kind") or ob.get("type") or ob.get("row_type") or "", tuple(sorted(ob.keys())))
        if kk not in kinds: kinds[kk] = [0, ob]
        kinds[kk][0] += 1
o.append("lines %d" % n)
for kk, (c, ob) in kinds.items():
    o.append("KIND %s count %d keys %s" % (kk[0], c, kk[1]))
    o.append("   shape " + json.dumps(shape(ob, 0, 3), ensure_ascii=False)[:2500])
W("extract_struct.txt", "\n".join(o) + "\n")
