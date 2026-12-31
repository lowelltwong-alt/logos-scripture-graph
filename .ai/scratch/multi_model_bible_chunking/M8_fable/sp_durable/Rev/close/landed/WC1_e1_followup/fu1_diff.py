import hashlib, json, difflib, sys, os, subprocess
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = os.path.dirname(os.path.abspath(__file__)); MIR = os.path.join(OUT, "mirror")
PINS = [
 (SP + r"\Rev\close\reviewed_book_joined.v1.jsonl", "063cd23d817c8e730fcf563ce0c8ddd975b44068d7653a6e3d8ee5bddaff13f1", "book_inforce_063cd23d.jsonl"),
 (SP + r"\Rev\close\reviewed_book_joined.v1.jsonl.pre_b93d26f176a2", "b93d26f176a271af6712a85a569f28802b42cf7de54798c03abb7193e7b8fe37", "book_pre.jsonl"),
 (SP + r"\Rev\close\reviewed_book_joined.v1.jsonl.pre_8d1304c38a60", "8d1304c38a6007fcdf984db537a29236a020005fcb7eb3e3d2502c7a7fc51d86", "book_confirmed_8d1304c3.jsonl"),
 (SP + r"\Rev\rev_web_departures.v1.json", "05db336be187e00852f1d40874f7ae4c718dc77388af5e0558b711db373ba6c3", "rev_web_departures.v1.json"),
]
res = {"pins": []}; ok = True
for src, want, name in PINS:
    b = open(src, "rb").read(); got = hashlib.sha256(b).hexdigest()
    open(os.path.join(MIR, name), "wb").write(b)
    m = got == want; ok &= m
    res["pins"].append({"path": src, "sha256": got, "match": m, "mirror": name})
    print(name, "MATCH" if m else "MISMATCH", got[:12], "CR", b.count(b"\r"), "LF", b.count(b"\n"))
for name, want in (("Rev_web_clean.txt", "da11ac95"), ("check_web_quotes.py", "2a39c506"), ("Rev_rp.txt", "fd995472")):
    g = hashlib.sha256(open(os.path.join(MIR, name), "rb").read()).hexdigest(); ok &= g.startswith(want); print(name, "mirror still", g[:8], g.startswith(want))
if not ok: print("HARD STOP"); sys.exit(2)
L = lambda n: open(os.path.join(MIR, n), "rb").read().split(b"\n")
pre, mid, cur = L("book_pre.jsonl"), L("book_confirmed_8d1304c3.jsonl"), L("book_inforce_063cd23d.jsonl")
def dl(a, b): return [i + 1 for i in range(max(len(a), len(b))) if (a[i] if i < len(a) else None) != (b[i] if i < len(b) else None)]
res["differing_lines_pre_vs_inforce"] = dl(pre, cur); res["differing_lines_confirmed_vs_inforce"] = dl(mid, cur)
print("pre vs in-force:", res["differing_lines_pre_vs_inforce"], " confirmed vs in-force:", res["differing_lines_confirmed_vs_inforce"], "n", len(pre), len(cur))
dep = json.load(open(os.path.join(MIR, "rev_web_departures.v1.json"), encoding="utf-8"))
def walk(o, p=""):
    if isinstance(o, dict):
        if isinstance(o.get("disclosure_line"), str): yield p, o
        for k, v in o.items(): yield from walk(v, p + "." + k)
    elif isinstance(o, list):
        for i, v in enumerate(o): yield from walk(v, "%s[%d]" % (p, i))
WORDS = {83: "each one according to his works", 85: "I will give him these things"}
res["rows"] = []
enc = lambda s: json.dumps(s, ensure_ascii=False)[1:-1].encode("utf-8")
def spans(va, vb):
    out = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, va, vb, autojunk=False).get_opcodes():
        if tag != "equal": out.append({"tag": tag, "old": va[i1:i2], "new": vb[j1:j2], "old_at": [i1, i2], "new_at": [j1, j2]})
    return out
for ln in (83, 85):
    a, m, c = (json.loads(x[ln - 1]) for x in (pre, mid, cur))
    ch = [k for k in sorted(set(a) | set(c)) if a.get(k, "<ABSENT>") != c.get(k, "<ABSENT>")]
    row = {"line": ln, "decision_id": c.get("decision_id"), "span": c.get("span"), "keys_same": list(a) == list(c), "changed_fields": ch}
    print("== line", ln, row["decision_id"], row["span"], "changed fields:", ch, "keys same:", row["keys_same"])
    old, midv, new = a["device_notes"], m["device_notes"], c["device_notes"]
    row["raw_swap_ok"] = pre[ln - 1].count(enc(old)) == 1 and pre[ln - 1].replace(enc(old), enc(new)) == cur[ln - 1]
    row["spans_pre_to_inforce"] = spans(old, new); row["spans_confirmed_to_inforce"] = spans(midv, new)
    print("   raw swap ok:", row["raw_swap_ok"])
    for nm in ("spans_pre_to_inforce", "spans_confirmed_to_inforce"):
        print("  ", nm)
        for s in row[nm]: print("     ", s["tag"], s["old_at"], s["new_at"], "OLD:", repr(s["old"]), "NEW:", repr(s["new"]))
    hits = [(p, o) for p, o in walk(dep) if WORDS[ln] in o["disclosure_line"]]
    row["dep_hits"] = [{"path": p, "keys": sorted(o.keys()), "disclosure_line": o["disclosure_line"], "small": {k: v for k, v in o.items() if k != "disclosure_line" and isinstance(v, (str, int)) and len(str(v)) < 80}} for p, o in hits]
    for h in row["dep_hits"]:
        dlne = h["disclosure_line"]
        h["in_new"] = new.count(dlne); h["in_confirmed"] = midv.count(dlne); h["in_pre"] = old.count(dlne)
        print("   DEP", h["path"], h["small"]); print("     line:", dlne); print("     byte-present in pre/confirmed/in-force field:", h["in_pre"], h["in_confirmed"], h["in_new"])
        if h["in_new"]:
            i = new.find(dlne); print("     BEFORE(120):", new[max(0, i - 120):i]); print("     AFTER(420):", new[i + len(dlne):i + len(dlne) + 420])
            h["after_text"] = new[i + len(dlne):i + len(dlne) + 420]; h["pos"] = i
        else:
            j = new.find(WORDS[ln]); print("     WINDOW:", new[max(0, j - 330):j + 520])
    row["full_new"] = new
    res["rows"].append(row)
res["member"] = {}
for tag, src in (("in_force", cur),):
    p = os.path.join(MIR, "rows83_85_inforce.jsonl"); open(p, "wb").write(src[82] + b"\n" + src[84] + b"\n")
    o = subprocess.run([sys.executable, "-I", "-X", "utf8", "-B", os.path.join(MIR, "check_web_quotes.py"), p], capture_output=True, text=True, encoding="utf-8")
    try: j = json.loads(o.stdout)
    except Exception: j = {"error": o.stderr[-500:]}
    res["member"][tag] = {"exit": o.returncode, "out": j}
    print("== member in-force exit", o.returncode, j.get("status"), "flags", j.get("flag_count"), "checked", j.get("quotes_checked"), "warns", j.get("neighbor_only_warn_count"), j.get("error", ""))
    for f in j.get("flags", []): print("    ", f.get("path"), "|", f.get("issue", "verbatim-miss"), "|", f.get("quote", ""))
json.dump(res, open(os.path.join(OUT, "fu1_diff.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
