import json, os, re, subprocess, sys, hashlib
OUT = os.path.dirname(os.path.abspath(__file__)); MIR = os.path.join(OUT, "mirror")
sys.path.insert(0, MIR)
import rev_lib
web, _ = rev_lib.load_verse_maps()
rp = {}
for ln in open(os.path.join(MIR, "Rev_rp.txt"), encoding="utf-8").read().split("\n")[356:363]:
    k, t = ln.split("\t", 1); rp[k] = t
d = json.load(open(os.path.join(OUT, "step1_diff.json"), encoding="utf-8"))
pre = open(os.path.join(MIR, "book_pre.jsonl"), "rb").read().split(b"\n")
post = open(os.path.join(MIR, "reviewed_book_joined.v1.jsonl"), "rb").read().split(b"\n")
res = {"rows": [], "web_keys_loaded": len(web), "rp_keys": sorted(rp)}
for row in d["rows"]:
    ln = row["line"]; a = json.loads(pre[ln-1]); b = json.loads(post[ln-1])
    new = b["device_notes"]; old = a["device_notes"]
    r = {"line": ln, "span_field": b.get("span"), "decision_id": b.get("decision_id"), "id_like": {k: b[k] for k in b if k in ("decision_id","span","id","unit_id","chunk_id")},
         "checks": []}
    print("== line", ln, r["id_like"])
    # rebuild: apply spans to old, must equal new; and re-dump with new field into pre raw line == post raw line
    x = old
    for sp in sorted(row["spans"], key=lambda s: -s["old_at"][0]):
        assert x[sp["old_at"][0]:sp["old_at"][1]] == sp["old"]
        x = x[:sp["old_at"][0]] + sp["new"] + x[sp["old_at"][1]:]
    r["spans_rebuild_equals_new"] = (x == new)
    enc = lambda s: json.dumps(s, ensure_ascii=False)[1:-1].encode("utf-8")
    r["raw_line_swap_equals_post"] = (pre[ln-1].count(enc(old)) == 1 and pre[ln-1].replace(enc(old), enc(new)) == post[ln-1])
    print("   rebuild==new", r["spans_rebuild_equals_new"], " raw pre line with field swapped == post line", r["raw_line_swap_equals_post"])
    # every curly English quote + its ref in NEW
    for m in re.finditer("\u201c([^\u201d]+)\u201d \\(web:(Rev\\.\\d+\\.\\d+)\\)", new):
        q, ref = m.group(1), m.group(2); vt = web[ref]["text"]
        touched = any(sp["new_at"][0] >= m.start() - 1 and sp["new_at"][1] <= m.end() + 1 for sp in row["spans"])
        others = [k for k in web if k != ref and q in web[k]["text"]]
        c = {"kind": "web", "quote": q, "ref": ref, "in_changed_span": touched, "exact_substring_of_cited_verse": q in vt,
             "count_in_verse": vt.count(q), "also_in_other_ch20_21_verses": others, "verse_text": vt}
        r["checks"].append(c); print("   WEB", ref, repr(q), "exact:", q in vt, "changed:", touched, "others:", others); print("      verse:", vt)
    # Greek signals whose curly quotes were removed
    for sp in row["spans"]:
        if sp["tag"] == "delete" and sp["old"] == "\u201c":
            j = sp["new_at"][0]; m = re.match("([^()]+?) \\(rp:(Rev\\.\\d+\\.\\d+)\\)", new[j:])
            g, ref = m.group(1), m.group(2)
            c = {"kind": "rp", "greek": g, "ref": ref, "exact_substring_of_cited_verse": g in rp[ref], "old_had": "\u201c" + g + "\u201d" == old[sp["old_at"][0]:sp["old_at"][0] + len(g) + 2]}
            r["checks"].append(c); print("   RP ", ref, g, "exact:", c["exact_substring_of_cited_verse"], "old was same Greek in curly:", c["old_had"])
    r["curly_counts"] = {"old": [old.count("\u201c"), old.count("\u201d")], "new": [new.count("\u201c"), new.count("\u201d")]}
    r["straight_single_quote_spans_left_in_new"] = re.findall(r"(?<![A-Za-z])'[^']{3,80}'(?![A-Za-z])", new)[:8]
    print("   curly open/close old", r["curly_counts"]["old"], "new", r["curly_counts"]["new"], " straight-single spans left:", r["straight_single_quote_spans_left_in_new"])
    res["rows"].append(r)
# member run on two-row extracts (lines 83, 85) with the lane shim
res["member"] = {}
for tag, src in (("before", pre), ("after", post)):
    p = os.path.join(MIR, "rows83_85_%s.jsonl" % tag)
    open(p, "wb").write(src[82] + b"\n" + src[84] + b"\n")
    o = subprocess.run([sys.executable, "-I", "-X", "utf8", "-B", os.path.join(MIR, "check_web_quotes.py"), p], capture_output=True, text=True, encoding="utf-8")
    try: j = json.loads(o.stdout)
    except Exception: j = {"error": o.stderr[-600:]}
    res["member"][tag] = {"exit": o.returncode, "out": j}
    print("== member", tag, "exit", o.returncode, "status", j.get("status"), "flags", j.get("flag_count"), "checked", j.get("quotes_checked"), "warns", j.get("neighbor_only_warn_count"), j.get("error", ""))
    for f in j.get("flags", []): print("    ", f.get("path"), "|", f.get("issue", "verbatim-miss"), "|", f.get("quote", ""), f.get("refs_nearby", ""))
mp = os.path.join(MIR, "shim_misses.log")
res["shim_misses"] = sorted(set(open(mp, encoding="utf-8").read().split())) if os.path.isfile(mp) else []
print("shim misses:", res["shim_misses"])
json.dump(res, open(os.path.join(OUT, "step2_witness.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
