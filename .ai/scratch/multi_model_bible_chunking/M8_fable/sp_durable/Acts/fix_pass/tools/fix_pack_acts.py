"""Build the packs of Acts' one fix pass (OW-40) from the rows after the scripted sign rewrite. Read-only on SP; writes PACK_DIR/pack_FX1.jsonl, pack_FX2.jsonl, pack_FX3.jsonl and pack.json.
Items (each names its row, its field as a pointer such as device_notes or observed_substrate_signals[2], and the exact sentence to replace, or a whole row for a span):
  SPAN       rows 027 and 028: 7:1 leaves 027 and opens 028 (6:8-6:15 and 7:1-7:8), both readers' reasons beside (the coordinating session's ruling 1)
  POINT      the judge's four points on rows 119-121 (decision_trail/ruling/AFTER_ROWS.json)
  FACT       row 112 (20:36 names no shore) and row 113 (the kiss verb is G2705, not G2805), with the readers' words and the layer's facts
  SAVED      wording items saved for the fix pass in CYCLE_STATE (W01-003, W03-003, W05-004, W05-010) and row 129's unit type
  SIGN_LEFT  sign notes the script could not rewrite, with the verse's SBLGNT signed words; SIGN_NEAR the 37 that fit only a word where the editions differ, to read and say
  GNUM       every Strong's citation the layer check flags (not at the verses named, no gloss or Greek form near it, a scoped count), with the number's glosses and RP places
  MARK       every paragraph mark or signal given with a description of its verse (112's kind), with the verse's WEB text
A sentence with items of several kinds goes whole to the lowest lane: FX1 (SPAN, POINT, FACT, SAVED, SIGN_*), FX2 (GNUM), FX3 (MARK).
usage: fix_pack_acts.py BASE_ROWS.jsonl GNUM.json SIGN_LEFT.jsonl SIGN_LIST.jsonl READER_ITEMS.json AFTER_ROWS.json ACTS_DIR PACK_DIR"""
import collections, json, re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8"); a = sys.argv; rd = lambda p: Path(p).read_text(encoding="utf-8")  # noqa: E731
rows = [json.loads(l) for l in rd(a[1]).split("\n") if l]; R = {r["decision_id"]: r for r in rows}; A = Path(a[7]); OUT = Path(a[8])
sys.path.insert(0, str(A / "tools")); import acts_lib  # noqa: E402
WIT = acts_lib.load_witnesses(); web = WIT["web"]
LEM = {}
for l in open(A / "lexical/acts_lemmas.v1.jsonl", encoding="utf-8"):
    e = json.loads(l); LEM[re.sub(r"^G0*", "G", e["key"])] = {"headword": (e.get("headwords") or {}).get("value"), "glosses": sorted(set(re.findall(r'"gloss":\s*"([^"]*)"', l)))[:6], "rp_places_in_acts": ((e.get("book_occurrences") or {}).get("rp") or {}).get("refs")}
SPLIT = re.compile(r"(?<=[.;!?\]])\s+(?=[A-Z«(\[])")
def fields(r):
    for k, v in r.items():
        if k in ("decision_id", "span", "provenance", "writer_decision_id", "book", "model_id"): continue
        if isinstance(v, str): yield k, v
        elif isinstance(v, list):
            for i, x in enumerate(v):
                if isinstance(x, str): yield "%s[%d]" % (k, i), x
def sentence(row, field, needle):
    """The one sentence of the field (or of any item of a list field, field "name[]" or "/name") that holds needle; None if not exactly one."""
    f = field.strip("/"); cand = [(k, t) for k, t in fields(R[row]) if k == f or (f.endswith("[]") and k.startswith(f[:-2] + "["))]
    hits = [(k, s) for k, t in cand for s in SPLIT.split(t) if needle in s]
    return hits[0] if len(hits) == 1 else (None, None)
items, miss = [], []
def add(kind, row, field, needle, **ev):
    k, s = sentence(row, field, needle)
    if s is None:
        f = field.strip("/"); txt = {kk: t for kk, t in fields(R[row]) if kk == f or (f.endswith("[]") and kk.startswith(f[:-2] + "["))}
        miss.append({"kind": kind, "row": row, "field": field, "needle": needle[:120]}); items.append({"kind": kind, "row": row, "field": f, "sentence": None, "field_texts": txt, "note": "not found as one sentence: give old as an exact substring of one of field_texts", **ev}); return
    items.append({"kind": kind, "row": row, "field": k, "sentence": s, **ev})
RI = json.loads(rd(a[5])); why = collections.defaultdict(dict)
for x in RI: why[x["decision_id"]][x["reader"]] = {"verdict": x["verdict"], "note": x["note"], "claims_wrong": x["claims_wrong"]}
for rid, sp in (("M8-Acts-027", "Acts.6.8-Acts.6.15"), ("M8-Acts-028", "Acts.7.1-Acts.7.8")):
    items.append({"kind": "SPAN", "row": rid, "field": "*", "sentence": None, "span_now": R[rid]["span"], "span_asked": sp, "readers": why[rid], "row_now": R[rid]})
for p in json.loads(rd(a[6]))["wrong_in_the_rows"]:
    rid = {"21:40-22:5": "M8-Acts-121", "21:37-21:39": "M8-Acts-120", "21:31-21:36": "M8-Acts-119"}[p["where"].split(",")[0].strip()]
    items.append({"kind": "POINT", "row": rid, "field": p["where"].split(",", 1)[1].strip(), "sentence": None, "judge_point": p})
add("FACT", "M8-Acts-112", "observed_substrate_signals[]", "with the prayer on the shore", readers=why["M8-Acts-112"], web={"20:36": web[(20, 36)], "21:5": web[(21, 5)]}, rp={"20:36": WIT["rp"].get((20, 36)), "21:5": WIT["rp"].get((21, 5))})
add("FACT", "M8-Acts-113", "device_notes", "The kiss, G2805", readers=why["M8-Acts-113"], layer={"G2705": LEM.get("G2705"), "G2805": LEM.get("G2805")})
for rid, f, needle, what in (("M8-Acts-003", "*", "Romans 12:12", "W01-003 marks as ASSUMED that Romans 12:12 and Colossians 4:2 speak of persisting in prayer; read both verses and give the real tier, or leave the sentence out."),
                             ("M8-Acts-028", "*", "7:30", "W03-003: the verb of 7:2 and 7:30 also stands at 7:26, of Moses (a wording point from the writer stage)."),
                             ("M8-Acts-053", "*", "G4905", "W05-004: G4905 stands at 10:45 and 11:12 too."), ("M8-Acts-059", "*", "G4369", "W05-010: G4369 at 13:36 left out.")):
    hit = [(k, s) for k, t in fields(R[rid]) for s in SPLIT.split(t) if needle in s]
    if hit: items.append({"kind": "SAVED", "row": rid, "field": hit[0][0], "sentence": hit[0][1], "note": what, "other_sentences_with_it": len(hit) - 1})
    else: miss.append({"kind": "SAVED", "row": rid, "needle": needle})
items.append({"kind": "SAVED", "row": "M8-Acts-129", "field": "unit_type", "sentence": None, "note": "S3: unit_type 'letter' while 23:23-24 are orders and the letter is 23:25-30; consider secondary_unit_type, or say so in the prose.", "now": {"unit_type": R["M8-Acts-129"]["unit_type"], "secondary_unit_type": R["M8-Acts-129"].get("secondary_unit_type")}})
for e in [json.loads(l) for l in rd(a[3]).split("\n") if l]:
    add("SIGN_LEFT", e["row"], e["field"], e["words"], verse=e["verse"], description=e["words"], sblgnt_signed_words=e["sblgnt_signed_words"], why_left=e["why_left"])
for e in [json.loads(l) for l in rd(a[4]).split("\n") if l]:
    if e["kind"] == "NEAR": add("SIGN_NEAR", e["row"], e["field"], e["words"], verse=e["verse"], description=e["words"], signed=e["signed"])
G = json.loads(rd(a[2]))
for kind, L in (("not at the verses named", G["not_at_the_verses"]), ("no gloss or Greek form near it", G["gloss_not_near"]), ("a scoped count to read", [c for c in G["count_claims"] if c["flag"] is None])):
    for h in L:
        for g in ([h["g"]] if "g" in h else h["numbers"]): add("GNUM", h["row"], h["field"], h["sentence"][:60], number=g, flag=kind, lemma=LEM.get(g))
MK = re.compile(r"(?i)\b(?:pilcrow|paragraph|capital|NARRATIVE_TRANSITION|transition)\w*[a-z ]{0,14} (?:at|on|before) (\d{1,2}):(\d{1,2}), (?:with|where|as|the|at|in|on|of)\b[^,;.\"]{3,70}")
for r in rows:
    for k, t in fields(r):
        for s in SPLIT.split(t):
            for m in MK.finditer(s):
                v = (int(m[1]), int(m[2]))
                if v in web: items.append({"kind": "MARK", "row": r["decision_id"], "field": k, "sentence": s, "description": m[0], "verse": "%d:%d" % v, "web": web[v], "rp": WIT["rp"].get(v), "sblgnt": WIT["sbl"].get(v)})
# one sentence, one lane
LANE = {"SPAN": 1, "POINT": 1, "FACT": 1, "SAVED": 1, "SIGN_LEFT": 1, "SIGN_NEAR": 1, "GNUM": 2, "MARK": 3}; low = {}
for x in items:
    if x["sentence"]: key = (x["row"], x["field"], x["sentence"]); low[key] = min(low.get(key, 9), LANE[x["kind"]])
packs = collections.defaultdict(list)
for x in items: packs["FX%d" % (low[(x["row"], x["field"], x["sentence"])] if x["sentence"] else LANE[x["kind"]])].append(x)
OUT.mkdir(parents=True, exist_ok=True); man = {"base_rows_sha256": __import__("hashlib").sha256(Path(a[1]).read_bytes()).hexdigest(), "packs": {}, "not_located": miss}
for p, L in sorted(packs.items()):
    for i, x in enumerate(L, 1): x["n"] = i
    with open(OUT / ("pack_%s.jsonl" % p), "xb") as fh: fh.write("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in L).encode("utf-8"))
    man["packs"][p] = {"items": len(L), "sentences": len({(x["row"], x["field"], x["sentence"]) for x in L if x["sentence"]}), "kinds": dict(collections.Counter(x["kind"] for x in L)), "rows": len({x["row"] for x in L})}
with open(OUT / "pack.json", "xb") as fh: fh.write((json.dumps(man, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(json.dumps({k: v for k, v in man["packs"].items()}, ensure_ascii=False)); print(json.dumps({"not_located": len(miss), "by_kind": dict(collections.Counter(m["kind"] for m in miss))}))
