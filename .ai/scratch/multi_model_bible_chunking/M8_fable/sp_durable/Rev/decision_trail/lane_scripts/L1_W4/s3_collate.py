"""L1 W4 second pass: quotation collation by quote unit, re-measure of the row's MEASURED facts, device sub-lists.
Usage: python -B s3_collate.py <rows_copy.jsonl>   (prints a summary; writes nothing)"""
import json, re, sys
from pathlib import Path

SP = Path(r"C:\wt\logos-t423-m8-fable\.ai\scratch\multi_model_bible_chunking\M8_fable\sp_durable")
sys.path.insert(0, str(SP / "Rev" / "tools"))
import rev_lib as RL  # noqa: E402
from greek_lib import skeleton  # noqa: E402

W = RL.load_witnesses()
PM = RL.load_pmarks()
DV = json.loads((SP / "Rev/rev_device_inventory.json").read_text(encoding="utf-8"))
DEP = json.loads((SP / "Rev/rev_web_departures.v1.json").read_text(encoding="utf-8"))
rows = [json.loads(l) for l in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines() if l.strip()]
GREEK = re.compile(r"[\u0370-\u03FF\u1F00-\u1FFF]")
LATIN = re.compile(r"[A-Za-z0-9(\[]")


def cv_of(c, v):
    return (int(c), int(v))


n_gr = n_gr_ok = 0
n_en = n_en_ok = 0
fails = []
# 1. prose units: maximal non-Latin run immediately before "(face:Rev.C.V)"
TOK = re.compile(r"\((web|rp|sbl):Rev\.(\d+)\.(\d+)\)")
for r in rows:
    rid = r["decision_id"]
    for f, val in r.items():
        vals = [val] if isinstance(val, str) else ([x for x in val if isinstance(x, str)] if isinstance(val, list) else [])
        for s in vals:
            for m in TOK.finditer(s):
                face, cv = m.group(1), cv_of(m.group(2), m.group(3))
                pre = s[:m.start()]
                # walk back over non-Latin characters
                i = len(pre)
                while i > 0 and not LATIN.match(pre[i - 1]):
                    i -= 1
                unit = pre[i:].strip().strip(",;:").strip()
                if face == "web":
                    q = re.search(r"“([^”]+)”\s*$", pre)
                    if q:
                        n_en += 1
                        ok = RL.web_quote_found(q.group(1), [W["web"][cv]])
                        n_en_ok += ok
                        if not ok:
                            fails.append((rid, f, "WEB", cvs := "%d:%d" % cv, q.group(1)))
                    continue
                if not GREEK.search(unit):
                    continue
                n_gr += 1
                ok = unit in W[face].get(cv, "")
                n_gr_ok += ok
                if not ok:
                    fails.append((rid, f, face, "%d:%d" % cv, unit, RL.collate(unit, W[face].get(cv, ""))))
    # 2. refs entries: "face:Rev.C.V [...] ...: <Greek> (TIER)"
    for e in r.get("boundary_evidence_refs", []):
        m = re.match(r"(web|rp|sbl):Rev\.(\d+)\.(\d+)", e)
        g = re.search(r":\s([^A-Za-z(]*[\u0370-\u03FF\u1F00-\u1FFF][^A-Za-z(]*)\s\((?:EXTRACTED|MEASURED|INFERRED)\)\s*$", e)
        if m and g:
            face, cv = m.group(1), cv_of(m.group(2), m.group(3))
            unit = g.group(1).strip()
            n_gr += 1
            ok = unit in W[face if face != "web" else "rp"].get(cv, "")
            n_gr_ok += ok
            if not ok:
                fails.append((rid, "refs", face, "%d:%d" % cv, unit))
    # single-quoted English inside device_notes/rationale (word level), checked against span verses
    m = re.match(r"Rev\.(\d+)\.(\d+)-Rev\.(\d+)\.(\d+)$", r["span"])
    span_txt = []
    order = [(c, v) for c in sorted(RL.LAST_VERSE) for v in range(1, RL.LAST_VERSE[c] + 1)]
    a, b = cv_of(m.group(1), m.group(2)), cv_of(m.group(3), m.group(4))
    span = order[order.index(a): order.index(b) + 1]
    for f in ("boundary_rationale", "device_notes", "strongest_rejected_alternative"):
        for q in re.findall(r"(?<=[\s(])'([^'\n]{2,60})'(?=[\s;,.)])", str(r.get(f, ""))):
            n_en += 1
            ok = RL.web_quote_found(q, [W["web"][x] for x in span])
            n_en_ok += ok
            if not ok:
                fails.append((rid, f, "WEB-single", q))
print("GREEK units", n_gr, "byte-ok", n_gr_ok, "| WEB quotes", n_en, "ok", n_en_ok)
for x in fails:
    print("FAIL", x)

# 3. departure line equality for 6:14 and 8:7
for d in DEP["departure_list"]:
    if d["ref"] in ("Rev.6.14",):
        w6 = next(r for r in rows if r["decision_id"] == "W4-006")["device_notes"]
        print("6:14 disclosure line in W4-006 verbatim:", d["disclosure_line"] in w6, "| line:", d["disclosure_line"])

# 4. VISION SBL-only pairs
csc = DV["citation_sweep_constants"]
print("VISION_SBL_ONLY_PAIRS in 6-8:", [p for p in csc.get("VISION_SBL_ONLY_PAIRS", []) if (p[0] if isinstance(p[0], int) else 0) in (6, 7, 8)])
print("how_these_are_used[kai eidon]:", [h for h in DV["how_these_are_used"] if "frequent" in h])

# 5. re-measure the rows' MEASURED claims
sk = lambda cv: skeleton(W["rp"][cv])
print("7:3 sfragi stem:", "σφραγισ" in sk((7, 3)), "| 7:4:", "σφραγισ" in sk((7, 4)))
print("midverse note:", PM.get("rp_paragraph_midverse_note", "")[:400])
for v in (5, 6, 7, 8):
    t = W["rp"][(7, v)]
    heads = [m.start() for m in re.finditer(r"[ἘἐΕε]κ φυλῆς", t)]
    offs = PM["rp_paragraph_midverse_offsets"]["Rev.7.%d" % v]
    print("7:%d items" % v, len(heads), "heads", heads, "offs", offs,
          "within3:", all(any(abs(o - h) <= 3 for h in heads[1:]) for o in offs))
print("7:9 robe:", "περιβεβλημενουσ στολασ λευκασ" in sk((7, 9)), "| 7:13:", "περιβεβλημενοι τασ στολασ τασ λευκασ" in sk((7, 13)))
for v in (15, 16, 17):
    s = sk((7, v))
    print("7:%d speech forms" % v, [w for w in ("λεγ", "λεξ", "ειπ", "ειρηκ", "ερρεθ", "φωνη", "κραζ", "εκραξ") if w in s])
print("8:2 / 8:4 enopion tou theou:", "ἐνώπιον τοῦ θεοῦ" in W["rp"][(8, 2)], "ἐνώπιον τοῦ θεοῦ" in W["rp"][(8, 4)],
      "| 8:4 ends with it:", W["rp"][(8, 4)].rstrip(" .·").endswith("ἐνώπιον τοῦ θεοῦ"))
print("8:6 angel/trumpet stems:", "αγγελ" in sk((8, 6)), "σαλπιγγ" in sk((8, 6)), "| 8:2:", "αγγελ" in sk((8, 2)), "σαλπιγγ" in sk((8, 2)))
print("6:15 subject list:", W["rp"][(6, 15)][:200])
print("8:3 head:", W["rp"][(8, 3)][:80], "| 8:3 in cal list: see plan")
