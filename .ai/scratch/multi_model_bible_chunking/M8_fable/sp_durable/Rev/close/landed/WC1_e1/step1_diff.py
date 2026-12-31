import hashlib, json, shutil, difflib, sys, os
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_WC1"
MIR = OUT + r"\mirror"
PINS = [
 (SP + r"\Rev\close\reviewed_book_joined.v1.jsonl.pre_b93d26f176a2", "b93d26f176a271af6712a85a569f28802b42cf7de54798c03abb7193e7b8fe37", "book_pre.jsonl"),
 (SP + r"\Rev\close\reviewed_book_joined.v1.jsonl", "8d1304c38a6007fcdf984db537a29236a020005fcb7eb3e3d2502c7a7fc51d86", "reviewed_book_joined.v1.jsonl"),
 (SP + r"\Rev\Rev_web_clean.txt", "da11ac95555ebf45fec90692dd4c59a652da03c78670f757eaa1c9c35577e915", "Rev_web_clean.txt"),
 (SP + r"\Rev\Rev_rp.txt", "fd99547277308430ac12d16823daae05aca70b98c7ae0bc6c26e9ee6f6894319", "Rev_rp.txt"),
 (SP + r"\Rev\tools\check_web_quotes.py", "2a39c506a676a984f49ee48dc31318554707fe7cc7312c7afb37e36a79f35492", "check_web_quotes.py"),
]
res = {"pins": []}
ok = True
for src, want, name in PINS:
    b = open(src, "rb").read()
    got = hashlib.sha256(b).hexdigest()
    dst = os.path.join(MIR, name)
    with open(dst, "wb") as f: f.write(b)
    got2 = hashlib.sha256(open(dst, "rb").read()).hexdigest()
    m = (got == want == got2)
    ok &= m
    res["pins"].append({"path": src, "sha256": got, "match": m, "mirror": dst, "cr_bytes": b.count(b"\r"), "lines": b.count(b"\n")})
    print(name, "MATCH" if m else "MISMATCH", got[:12], "CR", b.count(b"\r"), "LF", b.count(b"\n"))
if not ok:
    print("HARD STOP: pin mismatch"); sys.exit(2)
pre = open(os.path.join(MIR, "book_pre.jsonl"), "rb").read().split(b"\n")
post = open(os.path.join(MIR, "reviewed_book_joined.v1.jsonl"), "rb").read().split(b"\n")
print("n split pre/post", len(pre), len(post))
difflines = [i + 1 for i in range(max(len(pre), len(post))) if (pre[i] if i < len(pre) else None) != (post[i] if i < len(post) else None)]
print("byte-differing lines:", difflines)
res["differing_lines"] = difflines
res["rows"] = []
for ln in (83, 85):
    a = json.loads(pre[ln - 1].decode("utf-8")); b = json.loads(post[ln - 1].decode("utf-8"))
    keys = list(a.keys()); kb = list(b.keys())
    print("== line", ln, "keys same order:", keys == kb, "nkeys", len(keys))
    idf = {k: a[k] for k in keys if k in ("id", "chunk_id", "row_id", "start", "end", "range", "ref", "verses", "unit_id")}
    print("   ident:", json.dumps(idf, ensure_ascii=False)[:300])
    changed = [k for k in sorted(set(keys) | set(kb)) if a.get(k, "<ABSENT>") != b.get(k, "<ABSENT>")]
    print("   changed fields:", changed)
    row = {"line": ln, "ident": idf, "changed_fields": changed, "spans": [], "keys_same": keys == kb}
    for k in changed:
        va, vb = a.get(k), b.get(k)
        if not (isinstance(va, str) and isinstance(vb, str)):
            va = json.dumps(va, ensure_ascii=False, sort_keys=True); vb = json.dumps(vb, ensure_ascii=False, sort_keys=True)
        print("   field", k, "len", len(va), "->", len(vb))
        sm = difflib.SequenceMatcher(None, va, vb, autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal": continue
            sp = {"field": k, "tag": tag, "old": va[i1:i2], "new": vb[j1:j2], "old_at": [i1, i2], "new_at": [j1, j2],
                  "ctx_before": va[max(0, i1 - 60):i1], "ctx_after": va[i2:i2 + 60]}
            row["spans"].append(sp)
            print("     ", tag, [i1, i2], [j1, j2]); print("        OLD:", repr(va[i1:i2])); print("        NEW:", repr(vb[j1:j2]))
            print("        ctx: ..." + va[max(0, i1 - 60):i1] + "[#]" + va[i2:i2 + 60] + "...")
        row.setdefault("full", {})[k] = {"old": va, "new": vb}
        lo=min(s["new_at"][0] for s in row["spans"] if s["field"]==k); hi=max(s["new_at"][1] for s in row["spans"] if s["field"]==k); print("   NEW WINDOW:", vb[max(0,lo-420):hi+260])
    # raw-byte check outside parsed json: reserialise compare
    res["rows"].append(row)
json.dump(res, open(os.path.join(OUT, "step1_diff.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("py lines", open(os.path.join(MIR, "check_web_quotes.py"), "rb").read().count(b"\n"))
