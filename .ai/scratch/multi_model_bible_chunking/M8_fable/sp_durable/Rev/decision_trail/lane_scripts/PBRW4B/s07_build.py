import json, os, re, sys, hashlib, unicodedata, collections
SP = r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable"
OUT = r"C:\Users\lowel\AppData\Local\Temp\claude\s\436798171448\scratchpad\rev_p0\lane_PBRW4B"
W = os.path.join(OUT, "work")
def sha(b): return hashlib.sha256(b).hexdigest()
def vmap(f):
    d = {}
    for l in open(os.path.join(SP, "Rev", f), encoding="utf-8").read().split("\n"):
        if "\t" in l:
            k, v = l.split("\t", 1); d[k] = v
    return d
RP = vmap("Rev_rp.txt"); SBL = vmap("Rev_sbl.txt")
base_path = os.path.join(SP, r"Rev\writer_landed\W4\W4_rows.jsonl")
base = open(base_path, "rb").read()
assert b"\r" not in base
lines = base.decode("utf-8").split("\n")
rows = {}
for i, l in enumerate(lines):
    if l.strip():
        r = json.loads(l); rows[r["decision_id"]] = [i, r]
orig = {k: json.loads(json.dumps(v[1], ensure_ascii=False)) for k, v in rows.items()}
items = [json.loads(l) for l in open(os.path.join(W, "items.jsonl"), encoding="utf-8").read().split("\n") if l.strip()]
def resolve(s):
    def rs(m):
        rid, field, pre, post = m.group(1).split("|")
        t = orig[rid][field]; a = t.index(pre); assert t.count(pre) == 1, pre
        b = t.index(post, a + len(pre)) + len(post)
        return t[a:b]
    return re.sub(r"\{\{rowslice:([^}]*)\}\}", rs, s)
def walk(o):
    if isinstance(o, str): return resolve(o)
    if isinstance(o, list): return [walk(x) for x in o]
    if isinstance(o, dict): return {k: walk(v) for k, v in o.items()}
    return o
items = [walk(x) for x in items]
by = collections.defaultdict(list)
corr = collections.OrderedDict()
for it in items:
    k = it.pop("kind"); it.pop("_batch", None); it.pop("_execution", None)
    if k == "correction": corr[it["key"]] = it
    else: by[k].append(it)
# corrections
out_corr = []; keyn = {}; touched = set()
for n, (key, c) in enumerate(corr.items(), 1):
    row = rows[c["row_id"]][1]; cur = row[c["field"]]
    if "list_sub" in c:
        a, b = c["list_sub"]
        assert isinstance(cur, list) and sum(x.count(a) for x in cur) == 1, key
        old = list(cur); new = [x.replace(a, b) for x in cur]
    else:
        pre, post = c["old_pre"], c["old_post"]
        assert cur.count(pre) == 1, (key, cur.count(pre))
        s = cur.index(pre)
        e = (cur.index(post, s + len(pre)) + len(post)) if post else s + len(pre)
        old = cur[s:e]; new = old
        for x, y in c["sub"]:
            assert new.count(x) == 1, (key, x); new = new.replace(x, y)
        assert cur.count(old) == 1, key
        cur2 = cur.replace(old, new); new_full = cur2
    row[c["field"]] = new if "list_sub" in c else new_full
    touched.add(c["row_id"]); keyn[key] = n
    out_corr.append({"n": n, "row_id": c["row_id"], "field": c["field"], "old": old, "new": new, "from_findings": c["from_findings"], "reason": c["reason"]})
new_lines = list(lines)
for rid in touched:
    i, r = rows[rid]; new_lines[i] = json.dumps(r, ensure_ascii=False)
corrected = "\n".join(new_lines).encode("utf-8")
open(os.path.join(W, "W4_rows_corrected.jsonl"), "wb").write(corrected)
after = sha(corrected)
# greek runs
G = "[\u0370-\u03ff\u1f00-\u1fff\u0300-\u036f\u2e00-\u2e2f\u2019\u02bc]"
RUN = re.compile("%s+(?:[ ,.;\u00b7\u0387]+%s+)*" % (G, G))
def leaves(o):
    if isinstance(o, str): yield o
    elif isinstance(o, list):
        for x in o: yield from leaves(x)
    elif isinstance(o, dict):
        for x in o.values(): yield from leaves(x)
def runs(o): return [m.group(0) for s in leaves(o) for m in RUN.finditer(s)]
same = all(collections.Counter(runs(orig[r])) == collections.Counter(runs(rows[r][1])) for r in rows)
# rulings
EXPECT = ["L1-W4-001", "L1-W4-002", "L1F-W4-005", "L1F-W4-006", "L1F-W4-007", "L2-W4-005", "L2-W4-006", "L2-W4-007", "L2-W4-008", "L2-W4-009", "L2-W4-010"] + ["L2O-W4-%03d" % i for i in range(13, 29)]
_last = collections.OrderedDict()
for r in by["ruling"]: _last[r["finding_id"]] = r
rul = list(_last.values())
ids = [r["finding_id"] for r in rul]
assert len(ids) == len(set(ids)), "dup ruling"
missing = [x for x in EXPECT if x not in ids]; assert not missing, missing
for r in rul:
    if r["disposition"] == "correction":
        assert any(r["finding_id"] in c["from_findings"] for c in out_corr), r["finding_id"]
        r["ref"] = "correction %d" % keyn[r["ref"]]
    else: assert r["ref"] is None
for c in out_corr:
    for f in c["from_findings"]: assert f in ids, f
fer = by["fer"]
assert sorted(x["finding_id"] for x in fer) == sorted(r["finding_id"] for r in rul if r["disposition"] == "for_fable_end_review")
order = {x: i for i, x in enumerate(EXPECT)}
rul.sort(key=lambda r: (order.get(r["finding_id"], 999), r["finding_id"]))
# 7:9 disclosure test (L1F's open point): RP quotations at 7:9 in the rows for 7:1-7:8 and 7:9-7:12
def norm(s, signs=False):
    ws = []
    for w in s.split():
        if signs and re.search("[\u2e00-\u2e2f]", w): ws.append("#SIGN#"); continue
        w = "".join(ch for ch in unicodedata.normalize("NFD", w) if unicodedata.category(ch)[0] == "L").lower()
        if w: ws.append(w)
    return " " + " ".join(ws) + " "
q79 = []
for rid in ("W4-007", "W4-008"):
    for s in leaves(orig[rid]):
        for m in RUN.finditer(s):
            tail = s[m.end():m.end() + 30]
            if (re.match(r"\s*\(rp:Rev\.7\.9\)", tail) or s.startswith("rp:Rev.7.9 ")) and m.group(0) in RP["Rev.7.9"]:
                q79.append(m.group(0))
sblm = norm(SBL["Rev.7.9"], signs=True)
q79res = [norm(q) in sblm for q in q79]
ver = by["verification"]
ver.append({"claim": "An open point of one reviewer: whether the RP words the rows for 7:1-7:8 and 7:9-7:12 quote from 7:9 meet an SBLGNT sign or are broken in SBLGNT. %d RP quotations cited to 7:9 were tested; each stands in SBLGNT's 7:9 as an unbroken run of the same words with no sign-bearing word inside it (letters compared, accents and punctuation set aside): %s. No SBLGNT disclosure is owed for them." % (len(q79), "all true" if all(q79res) and q79 else "NOT all true"), "how": "work/s07_build.py on work/W4_rows.jsonl, Rev_rp.txt and Rev_sbl.txt", "result": "confirmed" if all(q79res) and q79 else "refuted"})
ver.append({"claim": "The corrections add and remove no Greek run in any row: the multiset of Greek-script runs of every row is the same before and after", "how": "work/s07_build.py comparing the landed rows with work/W4_rows_corrected.jsonl", "result": "confirmed" if same else "refuted"})
lens = [("L1", "lens_L1_W4.json", "01db92bdc2a41d17719d01180e3ec579590e59fe6b3b0f5ace3707a07041e8a0"), ("L1F", "lens_L1F_W4.json", "a185855729df9c755e64f0d1e78420ce16348e3ab27bd4919a1dad590751f39c"), ("L2", "lens_L2_W4.json", "f41799a3d8bacadb24b8e8930bf1b32a8d36e1f4d6751337b12f92849d669b4d"), ("L2O", "lens_L2O_W4.json", "7d226460b902682c44bdd40dfd4a1d757e1de3e5f53ba6b4cca1e7e5da1f4da0")]
lens_inputs = []
for ln, fn, want in lens:
    got = sha(open(os.path.join(SP, "Rev", "review", "landed", fn), "rb").read()); assert got == want
    lens_inputs.append({"lane": ln, "path": "Rev/review/landed/" + fn, "sha256": got})
D = collections.OrderedDict()
D["attempt_id"] = "rev_review_pbr_w4b_a1"; D["execution_id"] = "rev_review_pbr_w4b_a1#e1"
D["book"] = "Rev"; D["lane"] = "PB"; D["part"] = "W4"
D["rows_file"] = {"path": "Rev/writer_landed/W4/W4_rows.jsonl", "sha256": sha(base)}
D["lens_inputs"] = lens_inputs
D["verdict"] = "ACCEPT_WITH_CORRECTIONS"
D["rulings"] = rul
D["corrections_in_order"] = out_corr
D["expected_rows_sha256_after"] = after
D["fixup_orders"] = []
D["dismissed"] = []
D["for_fable_end_review"] = fer
D["boundary_rulings"] = by["boundary_ruling"]
D["layer_rulings"] = by["layer_ruling"]
D["end_review"] = by["end_review"]
D["target_answers"] = by["target_answer"]
D["verification"] = ver
D["unresolved_uncertainty"] = by["uncertainty"]
# greek collation over the deliverable
allruns = runs(D); bad = [r for r in allruns if not any(r in v for v in RP.values()) and not any(r in v for v in SBL.values())]
D["greek_collation"] = {"strings_checked": len(allruns), "all_found": not bad, "method": "work/s07_build.py: no Greek was typed into this file. The Greek in it is carried by script from the landed rows (the old and new text of corrections 1 and 12 and one claim text), whose quotations were first verified against the witness files. After assembly every Greek-script run of this file, signs kept and nothing normalised, was tested as an exact substring of a verse line of Rev_rp.txt or Rev_sbl.txt."}
D["e19_selfreport"] = "I ran no listing and no glob, no existence check and no recursive search. Every Read, grep, sed, hash and script call named one exact file path written in the brief, or a file of my own under OUT; no call named a directory or used a wildcard. I opened no transcript, .output file, tool-result file or compaction summary."
D["limit"] = "one BOSS ruling on one part; candidate-only, non-authorizing research"
txt = json.dumps(D, ensure_ascii=False, indent=1) + "\n"
assert "\r" not in txt and "{{" not in txt
open(os.path.join(W, "draft_ruling.json"), "wb").write(txt.encode("utf-8"))
disp = collections.Counter(r["disposition"] for r in rul)
print("corrections", len(out_corr), "rows touched", sorted(touched), "after", after)
print("rulings", len(rul), dict(disp), "fer", len(fer), "boundary", len(by["boundary_ruling"]), "layer", len(by["layer_ruling"]), "end_review", len(by["end_review"]), "targets", len(by["target_answer"]), "verif", len(ver), "uncert", len(by["uncertainty"]))
print("greek runs in deliverable", len(allruns), "bad", bad, "| row greek multiset same:", same, "| 7:9 quotes", len(q79), q79res)
print("refuted verifications:", [v["claim"][:60] for v in ver if v["result"] != "confirmed"])
print("draft sha256", sha(txt.encode("utf-8")), "bytes", len(txt.encode("utf-8")))
if len(sys.argv) > 1 and sys.argv[1] == "final":
    open(os.path.join(OUT, "ruling_PBRW4B.json"), "wb").write(txt.encode("utf-8"))
    print("FINAL written", sha(open(os.path.join(OUT, "ruling_PBRW4B.json"), "rb").read()))
