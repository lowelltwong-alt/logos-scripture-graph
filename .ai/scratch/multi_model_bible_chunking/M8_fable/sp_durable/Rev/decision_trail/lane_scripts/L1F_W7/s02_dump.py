# L1F W7: dump the rows readably and the facts of the part (witness text, marks, devices, plan, rulings).
# Read-only on SP; writes only under work\.
import importlib.util, json, os, re, sys

SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
WORK = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_r\lane_L1F_W7\work"


def load_rev_lib():
    p = os.path.join(SP, r"Rev\tools\rev_lib.py")
    spec = importlib.util.spec_from_file_location("rev_lib", p)
    m = importlib.util.module_from_spec(spec)
    sys.modules["rev_lib"] = m
    spec.loader.exec_module(m)
    return m


def J(rel):
    with open(os.path.join(SP, rel), encoding="utf-8") as f:
        return json.load(f)


def in_range(c, v):
    return (c, v) == (13, 18) or (c, v) == (17, 1) or c in (14, 15, 16)


def to_pair(x):
    if isinstance(x, (list, tuple)) and len(x) == 2 and all(isinstance(i, int) for i in x):
        return (x[0], x[1])
    if isinstance(x, str):
        m = re.fullmatch(r"(?:Rev\.)?(\d+)[:.](\d+)", x)
        if m:
            return (int(m.group(1)), int(m.group(2)))
    return None


def walk_refs(o, path, acc):
    p = to_pair(o)
    if p is not None:
        acc.setdefault(path, []).append(p)
        return
    if isinstance(o, dict):
        for k, v in o.items():
            pk = to_pair(k)
            if pk is not None:
                acc.setdefault(path + "{keys}", []).append(pk)
            walk_refs(v, path + "." + str(k) if path else str(k), acc)
    elif isinstance(o, list):
        for v in o:
            walk_refs(v, path, acc)


def fmt(pairs):
    return " ".join("%d:%d" % p for p in sorted(set(pairs)))


def main():
    rl = load_rev_lib()
    W = rl.load_witnesses()
    rows = [json.loads(l) for l in open(os.path.join(WORK, "W7_rows.jsonl"), encoding="utf-8").read().split("\n") if l.strip()]
    out = []
    for r in rows:
        out.append("=" * 20 + " " + r["decision_id"] + " " + r["span"])
        for k, v in r.items():
            if isinstance(v, list):
                out.append("  [%s] (%d items)" % (k, len(v)))
                for i, e in enumerate(v):
                    out.append("     %d) %s" % (i, e if isinstance(e, str) else json.dumps(e, ensure_ascii=False)))
            elif isinstance(v, dict):
                out.append("  [%s] %s" % (k, json.dumps(v, ensure_ascii=False)))
            else:
                out.append("  [%s] %s" % (k, v))
    with open(os.path.join(WORK, "rows_dump.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(out) + "\n")
    print("rows_dump lines", len(out), "max line", max(len(x) for x in out))

    F = []
    order = [(13, 18)] + [(14, v) for v in range(1, 21)] + [(15, v) for v in range(1, 9)] + [(16, v) for v in range(1, 22)] + [(17, 1)]
    F.append("##### WEB")
    for c, v in order:
        F.append("W %d:%d %s" % (c, v, W["web"][(c, v)]))
    F.append("##### RP")
    for c, v in order:
        F.append("R %d:%d %s" % (c, v, W["rp"][(c, v)]))
    pm = rl.load_pmarks()
    F.append("##### PMARKS")
    for k in ["rp_paragraph_starts", "web_paragraph_starts", "web_paragraph_midverse", "rp_paragraph_midverse_without_start", "rp_sbl_differences"]:
        v = pm.get(k)
        acc = {}
        walk_refs(v, k, acc)
        allp = [p for ps in acc.values() for p in ps]
        F.append("%s total=%d inrange: %s" % (k, len(allp), fmt([p for p in allp if in_range(*p)])))
    for k in ["rp_paragraph_midverse", "rp_paragraph_midverse_offsets", "sbl_variant_sites"]:
        v = pm.get(k)
        ks = [to_pair(x) for x in v.keys()]
        F.append("%s keys total=%d inrange: %s" % (k, len(ks), fmt([p for p in ks if p and in_range(*p)])))
    for k in ["rp_paragraph_note", "rp_paragraph_midverse_note", "web_paragraph_note", "sbl_variant_note"]:
        F.append("%s: %s" % (k, str(pm.get(k))[:700]))
    sv = pm["sbl_variant_sites"]
    F.append("sbl_variant_sites sample: %s" % json.dumps(dict(list(sv.items())[:2]), ensure_ascii=False)[:400])
    d = pm.get("rp_sbl_differences")
    F.append("rp_sbl_differences type %s sample %s" % (type(d).__name__, json.dumps(d if not hasattr(d, "__len__") else (list(d.items())[:1] if isinstance(d, dict) else d[:3]), ensure_ascii=False)[:400]))

    inv = J(r"Rev\rev_device_inventory.json")
    F.append("##### DEVICE INVENTORY")
    fm = inv["formulae"]
    k0 = next(iter(fm))
    F.append("sample formula entry %s keys: %s" % (k0, list(fm[k0].keys()) if isinstance(fm[k0], dict) else type(fm[k0]).__name__))
    F.append("sample entry: %s" % json.dumps(fm[k0], ensure_ascii=False)[:1200])
    for k, e in fm.items():
        acc = {}
        walk_refs(e, "", acc)
        hit = {p: fmt([x for x in ps if in_range(*x)]) for p, ps in acc.items() if any(in_range(*x) for x in ps)}
        if hit:
            meta = {mk: e[mk] for mk in e if isinstance(e, dict) and isinstance(e[mk], (str, int)) and len(str(e[mk])) < 120} if isinstance(e, dict) else {}
            F.append("FORMULA %s meta=%s" % (k, json.dumps(meta, ensure_ascii=False)))
            for p, s in hit.items():
                F.append("    %s: %s" % (p, s))
    csc = inv["citation_sweep_constants"]
    F.append("csc keys: %s" % " ".join(csc.keys()))
    for k, v in csc.items():
        if k.endswith("_PAIRS"):
            acc = {}
            walk_refs(v, k, acc)
            allp = [p for ps in acc.values() for p in ps]
            ins = [p for p in allp if in_range(*p)]
            if ins:
                F.append("PAIRS %s total=%d inrange: %s" % (k, len(allp), fmt(ins)))
    for k in ["family_role", "DEVICE_NO_ONSET", "split_zone_hits"]:
        if k in csc:
            F.append("%s: %s" % (k, json.dumps(csc[k], ensure_ascii=False)[:2500]))
    F.append("attribution: %s" % json.dumps(inv["attribution"], ensure_ascii=False))
    F.append("paragraph_marks keys: %s" % list(inv["paragraph_marks"].keys()))
    for i, rc in enumerate(inv["reading_candidates"]):
        s = json.dumps(rc, ensure_ascii=False)
        if re.search(r"\b1[456][:.]\d+|\[1[456], ", s):
            F.append("reading_candidate %d: %s" % (i, s[:500]))
    for i, g in enumerate(inv.get("for_fable_end_review", [])):
        F.append("inv for_fable %d: %s" % (i, json.dumps(g, ensure_ascii=False)[:400]))

    sp = J(r"Rev\strategy_plan_Rev.json")
    F.append("##### STRATEGY PLAN")
    for p in sp["parents"]:
        if p.get("id") in ("P23", "P24", "P25", "P26", "P27", "P28", "P29"):
            F.append("PARENT %s" % json.dumps(p, ensure_ascii=False))
    for p in sp["parts"]:
        if json.dumps(p).find("W7") >= 0:
            F.append("PART %s" % json.dumps(p, ensure_ascii=False))
    cno = sp["cal_no_onset"]
    F.append("cal_no_onset keys %s" % list(cno.keys()))
    for k, v in cno.items():
        if isinstance(v, str):
            F.append("cal_no_onset.%s: %s" % (k, v[:1500]))
        else:
            acc = {}
            walk_refs(v, k, acc)
            allp = [p for ps in acc.values() for p in ps]
            F.append("cal_no_onset.%s total=%d inrange: %s" % (k, len(allp), fmt([p for p in allp if in_range(*p)])))
    F.append("lens: %s" % json.dumps(sp["lens"], ensure_ascii=False)[:600])
    F.append("zone_dispositions: %s" % json.dumps(sp["zone_dispositions"], ensure_ascii=False)[:300])
    for i, x in enumerate(sp["for_fable_end_review"]):
        s = json.dumps(x, ensure_ascii=False)
        if re.search(r"\b1[456]:\d+|Rev\.1[456]\.", s):
            F.append("plan for_fable %d: %s" % (i, s[:700]))

    dep = J(r"Rev\rev_web_departures.v1.json")
    F.append("##### DEPARTURES")
    for x in dep["departure_list"]:
        s = json.dumps(x, ensure_ascii=False)
        F.append("dep: %s" % s[:600] if re.search(r"1[456][:.]\d+", s) else "dep(other): %s" % s[:90])
    F.append("routed_to_end_review: %s" % json.dumps(dep["routed_to_end_review"], ensure_ascii=False)[:500])

    F.append("##### RULINGS")
    for rel, key in [(r"Rev\phase0_landed\T1B\t1_ruling_t1b.json", "writer_brief_rules"),
                     (r"Rev\phase0_landed\T3B\t3_ruling_t3b.json", "writer_brief_bindings"),
                     (r"Rev\phase0_landed\FXB\fx_ruling_fxb.json", "writer_brief_bindings")]:
        v = J(rel)[key]
        F.append("RULING %s %s type=%s len=%d" % (rel, key, type(v).__name__, len(v)))
        items = v if isinstance(v, list) else [{k: x} for k, x in v.items()] if isinstance(v, dict) else [v]
        for i, x in enumerate(items):
            F.append("   %d) %s" % (i, (x if isinstance(x, str) else json.dumps(x, ensure_ascii=False))[:900]))
    with open(os.path.join(WORK, "facts_dump.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(F) + "\n")
    print("facts_dump lines", len(F), "max line", max(len(x) for x in F), "bytes", sum(len(x.encode("utf-8")) + 1 for x in F))


main()
