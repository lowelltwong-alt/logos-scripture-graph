import hashlib, json, re, unicodedata
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\765481833964\scratchpad\rom_close\rom_close_TF6"
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
R = SP + r"\Rom"
rb = lambda p: open(p, "rb").read()
sha = lambda b: hashlib.sha256(b).hexdigest()
rec = json.loads(rb(R + r"\review\byte_fix\OT_SOURCE_fix2.json"))
out = {}
for w, d in rec["parts"].items():
    b, a = rb(SP + "\\" + d["before"]["path"].replace("/", "\\")), rb(SP + "\\" + d["after"]["path"].replace("/", "\\"))
    r = {"before_digest_ok": sha(b) == d["before"]["sha256"], "after_digest_ok": sha(a) == d["after"]["sha256"],
         "bytes": [len(b), len(a)]}
    bl, al = b.split(b"\n"), a.split(b"\n")
    r["lines"] = [len(bl), len(al)]
    diff = [i for i, (x, y) in enumerate(zip(bl, al)) if x != y]
    r["changed_rows"] = []
    rebuilt = list(bl)
    for i in diff:
        x, y = json.loads(bl[i]), json.loads(al[i])
        fl = [k for k in list(x) + [k for k in y if k not in x] if x.get(k) != y.get(k)]
        r["changed_rows"].append([x["decision_id"], fl, list(x) == list(y)])
    ids = {}
    for i, l in enumerate(bl):
        if l:
            j = json.loads(l); ids[j["decision_id"]] = i
    for c in d["changes"]:
        i = ids.get(c["row_id"])
        row = json.loads(bl[i]); f = row[c["field"]]
        ftxt = f if isinstance(f, str) else json.dumps(f, ensure_ascii=False)
        o = json.dumps(c["old"], ensure_ascii=False)[1:-1].encode(); n = json.dumps(c["new"], ensure_ascii=False)[1:-1].encode()
        c["_old_in_field"] = ftxt.count(c["old"]); c["_old_in_rowbytes"] = rebuilt[i].count(o); c["_old_in_file"] = b.count(o)
        rebuilt[i] = rebuilt[i].replace(o, n)
        arow = json.loads(al[i]); af = arow[c["field"]]
        r.setdefault("changes", []).append([c["row_id"], type(f).__name__, "old in field/row/file", c["_old_in_field"], c["_old_in_rowbytes"], c["_old_in_file"],
            "new in after", (af if isinstance(af, str) else json.dumps(af, ensure_ascii=False)).count(c["new"]), "old left", a.count(o)])
        print("-----", c["row_id"], {k: (v if len(str(v)) < 80 else type(v).__name__ + str(len(str(v)))) for k, v in arow.items()})
        print(af if isinstance(af, str) else json.dumps(af, ensure_ascii=False, indent=0))
    r["only_recorded_changes"] = b"\n".join(rebuilt) == a
    out[w] = r
print(json.dumps(out, ensure_ascii=False, indent=1))
open(OUT + r"\work\c1_diff.json", "wb").write(json.dumps(out, ensure_ascii=False, indent=1).encode())
# witnesses: doxology
def strip(s): return "".join(ch for ch in unicodedata.normalize("NFD", s) if not unicodedata.combining(ch)).lower()
for n in ("Rom_rp.txt", "Rom_sbl.txt", "Rom_web_clean.txt"):
    t = rb(R + "\\" + n).decode("utf-8").split("\n")
    print("==", n, len(t), "first", t[0][:60])
    for i, l in enumerate(t):
        s = strip(l)
        if any(k in s for k in ("δυναμενω υμας", "δυναμενω δε υμας", "σεσιγημεν", "μονω σοφω", "able to establish you", "kept secret", "only wise god")) or re.match(r"^\S*\s*\S*(14[:.]2[3-9]|15[:.]1\b|16[:.]2[3-9])", l):
            print(i, l[:170])
u = rb(R + r"\Rom_web.usfm").decode("utf-8")
for m in re.finditer(r"\\f .*?\\f\*", u, re.S):
    if re.search(r"14:2[3-6]|16:2[0-9]|14:24|[Dd]oxolog", m.group(0)): print("FN", m.start(), m.group(0)[:500])
for m in re.finditer(r"\\v 2[3-9] ", u):
    pass
i = u.rfind("\\c 16"); j = u.find("\\v 23", i); print("USFM 16:23ff", u[j:j+900])
i = u.find("\\c 14"); j = u.find("\\v 23", i); print("USFM 14:23ff", u[j:j+900])
