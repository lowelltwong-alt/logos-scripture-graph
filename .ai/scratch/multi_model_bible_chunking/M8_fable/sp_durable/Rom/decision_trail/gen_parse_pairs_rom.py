#!/usr/bin/env python3
"""Words that the two parsed Greek editions of Romans parse differently (decision-trail standard, T7), measured.

Source: the book's parsing product (lexical layer): RP's own codes and MorphGNT's codes for SBLGNT, word joined to word by the
product's `twin` link. A pair is listed when both sources name a value for case, gender, number, mood, tense or voice and the values
exclude each other. Not listed, and counted under `left_out`: the two sources' different names for one thing (parts of speech, "2nd
Aorist" beside "aorist", "Middle or Passive Deponent" beside "middle" or "passive"), values only one source gives, and words with no
twin. Writes word, code, reading and source; whether a boundary rests on a word is judged by a lane, not here.
usage (from SP): gen_parse_pairs_rom.py --write | --check     WRITE SITE: Rom/decision_trail/parse_pairs_input.v1.json"""
import collections, hashlib, json, sys
from pathlib import Path
sys.dont_write_bytecode = True
BK = Path(__file__).resolve().parents[1]; M8 = BK.parents[1]; SRC = M8 / "lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl"; OUT = BK / "decision_trail/parse_pairs_input.v1.json"; ROWS = BK / "rows_v1_final.jsonl"
if not SRC.is_file(): SRC = next(p for p in (BK.parent / "lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl", M8.parent / "lexical_substrate/derived/Rom/review_products/rom_parsing.v1.jsonl") if p.is_file())
sha = lambda b: hashlib.sha256(b).hexdigest(); K = ("case", "gender", "number", "mood", "tense", "voice")
def norm(k, r):
    v = (r.get("parse_decoded") or {}).get("value") or {}; x = v.get(k)
    if k == "mood" and not x: x = v.get("form")
    if not x: return None
    x = x.lower().replace("2nd ", "")
    if k == "voice": return {"middle deponent": {"middle"}, "passive deponent": {"passive"}, "middle or passive deponent": {"middle", "passive"}, "middle or passive": {"middle", "passive"}}.get(x, {x})
    return {x}
def build():
    raw = SRC.read_bytes(); L = [json.loads(l) for l in raw.decode("utf-8").splitlines()]; by = {r["id"]: r for r in L}; rows = [json.loads(l) for l in ROWS.read_bytes().decode("utf-8").splitlines()]
    v = lambda s: tuple(int(x) for x in s.split(".")[-2:]); out, left = [], collections.Counter()
    for r in L:
        if r["witness"] != "rp": continue
        t = (r.get("twin") or {}).get("value")
        if not t: left["RP words with no joined word in SBLGNT"] += 1; continue
        s = by[t]; d = []
        for k in K:
            a, b = norm(k, r), norm(k, s)
            if a and b and not a & b: d.append(k)
            elif (a is None) != (b is None): left["a value that only one source gives: " + k] += 1
        pa, pb = (((x.get("parse_decoded") or {}).get("value") or {}).get("part_of_speech") for x in (r, s))
        if pa and pb and pa.lower() != pb.lower(): left["another name for the part of speech"] += 1
        if not d: continue
        u = [x for x in rows if v(x["span"].split("-")[0]) <= v(r["ref"]) <= v(x["span"].split("-")[-1])][0]; g = [int(x) for x in (*v(u["span"].split("-")[0]), *v(u["span"].split("-")[-1]))]
        f = lambda x: {"word": x["token"], "code": x["parse_code"]["value"], "parse": ", ".join("%s: %s" % (k, (x["parse_decoded"]["value"].get(k) or x["parse_decoded"]["value"].get("form") or "not given")) for k in d), "source": "%s (%s)" % ({"rp": "the Byzantine edition's own parsing", "sbl": "MorphGNT's parsing of SBLGNT"}[x["witness"]], x["parse_code"]["src"])}
        out.append({"verse": r["ref"], "differs_in": d, "rp": f(r), "sblgnt": f(s), "passage": u["span"], "decision_id": u["decision_id"], "verse_stands": "first" if v(r["ref"]) == tuple(g[:2]) else "last" if v(r["ref"]) == tuple(g[2:]) else "inside"})
    return (json.dumps({"schema": "rom_parse_pairs_input.v1", "book": "Rom", "rows_sha256": sha(ROWS.read_bytes()), "source_sha256": sha(raw), "tier": "MEASURED (the comparison); REPORTED (the parsings)", "left_out": dict(left), "pairs": out}, ensure_ascii=False, indent=1) + "\n").encode("utf-8"), out, left
b, out, left = build()
if sys.argv[1:] == ["--check"]: print("MATCH" if OUT.read_bytes() == b else "DIFFERS")
elif sys.argv[1:] == ["--write"]:
    with open(OUT, "xb") as o: o.write(b)
    print(len(out), dict(left)); print([(x["verse"], x["rp"]["word"], x["differs_in"], x["verse_stands"]) for x in out])
