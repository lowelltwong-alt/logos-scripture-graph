"""Every Acts word the two editions print alike but parse differently (case, gender, number, person, mood), with each
edition's word, parse code and source; plus the contested-count figures the writer brief states. Read-only on the layer.
The comparison is the one of Luke/phase0_records/orchestrator/rules_nums.py (twin pairs; an infinitive or a participle
counts as its own mood; a tense or voice label is not compared: the two schemes name those differently).
usage: parse_disagreements.py LEX_DIR OUT_JSON"""
import collections, hashlib, json, sys, unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
D = Path(sys.argv[1])
rd = lambda n: [json.loads(x) for x in (D / n).read_text(encoding="utf-8").splitlines() if x.strip()]  # noqa: E731
W, L = rd("acts_words.v1.jsonl"), rd("acts_lemmas.v1.jsonl")
ids = {w["id"]: w for w in W}
val = lambda w: {k: str(v).lower() for k, v in ((w.get("parse_decoded") or {}).get("value") or {}).items()}  # noqa: E731
mood = lambda v: {"infinitive": "infinitive", "participle": "participle"}.get(v.get("form"), v.get("mood"))  # noqa: E731
sk = lambda s: "".join(c for c in unicodedata.normalize("NFD", s) if c.isalpha()).lower()  # noqa: E731
out = []
for s in W:
    if s["witness"] != "sbl" or not s["twin"].get("value"):
        continue
    r = ids[s["twin"]["value"]]
    a, b = val(r), val(s)
    d = {}
    for f in ("case", "gender", "number", "person", "mood"):
        x, y = (mood(a), mood(b)) if f == "mood" else (a.get(f), b.get(f))
        if x and y and x != y:
            d[f] = {"rp": x, "sbl": y}
    if d:
        c, v = r["ref"].split(".")[1:]
        out.append({"verse": "%s:%s" % (c, v), "rp_word": r["token"], "sbl_word": s["token"],
                    "same_letters": sk(r["token"]) == sk(s["token"]), "differs_in": d,
                    "rp_parse": r["parse_code"]["value"], "sbl_parse": s["parse_code"]["value"],
                    "rp_source": "Robinson-Pierpont parsed text (set A, ACT.csv), through the layer, word id %s" % r["id"],
                    "sbl_source": "MorphGNT SBLGNT (set B, 65-Ac-morphgnt.txt), through the layer, word id %s" % s["id"],
                    "strongs": r["strongs"].get("value"),
                    "boundary_rests_on_it": "UNAVAILABLE: the rows are not written yet"})
res = {"schema": "acts_greek_parse_disagreements.draft", "book": "Acts", "made_by": "Acts/p0_scripts/parse_disagreements_acts.py",
       "words_sha256": hashlib.sha256((D / "acts_words.v1.jsonl").read_bytes()).hexdigest(),
       "compared": "case, gender, number, person, mood of each twin pair; tense and voice labels are not compared",
       "count": len(out), "entries": out}
Path(sys.argv[2]).write_bytes((json.dumps(res, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print("entries", len(out), "same letters", sum(e["same_letters"] for e in out), dict(collections.Counter("+".join(e["differs_in"]) for e in out)))
print("verses", " ".join(sorted({e["verse"] for e in out}, key=lambda x: tuple(map(int, x.split(":"))))))
x = L[0]["book_occurrences"]["sbl"]
print("sbl keys", list(x)[:12])
con = [(r["key"], r["book_occurrences"]["sbl"]["count"], r["book_occurrences"]["rp"]["count"], n) for r in L
       for n in [next((len(v) if isinstance(v, (list, dict)) else v for k, v in r["book_occurrences"]["sbl"].items() if "contest" in k), 0)] if n]
print("lemmas with contested sbl words", len(con), "with sbl count 0:", sorted([c for c in con if c[1] == 0], key=lambda c: -c[3])[:5])
for k in ("G1096", "G2424", "G2400"):
    r = next((r for r in L if r["key"] == k), None)
    print(k, r and (r["book_occurrences"]["rp"]["count"], r["book_occurrences"]["sbl"]["count"]))
w = [w for w in W if w["witness"] == "rp" and w["ref"] == "Acts.6.8"]
print([(x["token"], x["strongs"].get("value"), x["parse_code"]["value"]) for x in w if "V-" in x["parse_code"]["value"]][:4])
