"""Every word of Matthew that stands in both Greek editions (paired by the layer) and that their two parsed texts read differently: trail standard T7.
A difference counts if both texts mark the feature and give it different values. Left out, as naming and not reading: "2nd" forms against plain ones;
deponent labels against middle or passive; word-class names; a feature that only one of the two texts marks.
Kinds: case, gender, number, voice, tense, mood, person, kind of pronoun (which?/someone).
usage: greek_disagreements.py MATT_FOLDER ROWS.jsonl [--judged JUDGED.json --out OUT.json]
Without --judged it lists what it found, with the row and every sentence of that row that quotes the word or names its number. JUDGED.json: {"<verse> <n>": "YES: why" | "NO: why"}; every pair needs one."""
import hashlib, json, re, sys, unicodedata
from pathlib import Path
H = Path(sys.argv[1]); W = {}
for l in (H / "lexical/matt_words.v1.jsonl").open(encoding="utf-8"):
    r = json.loads(l); W[r["id"]] = r
bare = lambda s: re.sub(r"[^α-ω]", "", "".join(c for c in unicodedata.normalize("NFD", str(s).lower().replace("ς", "σ")) if not unicodedata.combining(c)))


def feats(r):
    d = {k: str(v).lower() for k, v in (r["parse_decoded"]["value"] or {}).items()}
    if d.get("form") and not d.get("mood"): d["mood"] = d["form"]
    d.pop("form", None); d["tense"] = re.sub(r"^2nd ", "", d.get("tense", "")); d["person"] = (re.match(r"[123]", d.get("person", "")) or [""])[0]; return d


def real(a, b):
    x, y = feats(a), feats(b); w = [k for k in ("case", "gender", "number", "tense", "mood", "person") if x.get(k) and y.get(k) and x[k] != y[k]]
    if {x.get("voice"), y.get("voice")} in ({"middle", "passive"}, {"middle", "active"}, {"active", "passive"}): w.append("voice")
    L = (b.get("lemma") or {}).get("value")
    if "pronoun" in x.get("part_of_speech", "") and L in ("τις", "τίς") and (("indefinite" in x["part_of_speech"]) != (L == "τις")): w.append("kind of pronoun")
    return w


raw = Path(sys.argv[2]).read_bytes(); rows = [json.loads(l) for l in raw.decode("utf-8").split("\n") if l.strip()]; t = lambda s: tuple(map(int, s.split(".")[1:])); out, n = [], 0
for a in W.values():
    tw = (a.get("twin") or {}).get("value") if a["witness"] == "rp" else None
    if tw not in W: continue
    n += 1; b = W[tw]; w = real(a, b)
    if not w: continue
    r = next(r for r in rows if t(r["span"].split("-")[0]) <= t(a["ref"]) <= t(r["span"].split("-")[1])); g = {x for q in (a, b) for x in ((q.get("strongs") or {}).get("value") or [])}; said = []
    for f, v in r.items():
        for s in re.split(r"(?<=[.)])\s+", " ".join(map(str, v)) if isinstance(v, list) else str(v)):
            if (bare(a["token"]) in [bare(z) for z in s.split()] or any(str(z) in s for z in g)): said.append(f + ": " + s)
    edge = a["ref"] in (r["span"].split("-")[0], r["span"].split("-")[1]); out.append({"verse": a["ref"], "differs_in": w, "rp": {"word": a["token"], "code": (a.get("parse_code") or {}).get("value"), "reads": {k: feats(a).get(k) for k in w}, "source": "Robinson-Pierpont parsed text, " + a["parse_code"]["src"], "tier": "REPORTED"}, "sblgnt": {"word": b["token"], "code": (b.get("parse_code") or {}).get("value"), "reads": {k: feats(b).get(k) for k in w}, "source": "MorphGNT SBLGNT, " + b["parse_code"]["src"], "tier": "REPORTED"}, "decision_id": r["decision_id"], "at_an_edge_verse": edge, "_said": said})
if "--out" not in sys.argv:
    print("pairs compared", n, "differ", len(out), "at an edge verse", sum(p["at_an_edge_verse"] for p in out), "the row speaks of the word", sum(bool(p["_said"]) for p in out))
    from collections import Counter
    print(Counter(k for p in out for k in p["differs_in"]))
    for p in out: print(p["verse"][5:], ",".join(p["differs_in"]), p["rp"]["word"], "|", p["rp"]["reads"], "/", p["sblgnt"]["reads"], "|", p["decision_id"][-3:], "EDGE" if p["at_an_edge_verse"] else "", "| SAID " + " // ".join(p["_said"])[:420] if p["_said"] else "")
    sys.exit(0)
J = json.loads(Path(sys.argv[sys.argv.index("--judged") + 1]).read_text(encoding="utf-8")); seen = {}
for p in out:
    p.pop("_said"); seen[p["verse"]] = seen.get(p["verse"], 0) + 1; k = "%s %d" % (p["verse"], seen[p["verse"]]); v = J.pop(k, ""); p["boundary_rests_on_it"] = v
    if not re.match(r"(YES|NO): \S.{11,}", v): sys.exit("REFUSED: no judgement for " + k)
if J: sys.exit("REFUSED: judgements for words that do not differ: %s" % sorted(J))
src = {"rp": "the RP text's own parse codes, as the layer stores them", "sblgnt": "the parse of the SBLGNT words (MorphGNT), as the layer stores it", "layer": "Matt/lexical/matt_words.v1.jsonl", "layer_sha256": hashlib.sha256((H / "lexical/matt_words.v1.jsonl").read_bytes()).hexdigest()}
with open(sys.argv[sys.argv.index("--out") + 1], "xb") as fh: fh.write((json.dumps({"schema": "m8_greek_disagreements.v1", "book": "Matt", "rows_sha256": hashlib.sha256(raw).hexdigest(), "pairs_compared": n, "how": __doc__.split("usage:")[0].strip(), "sources": src, "pairs": out}, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(len(out), "pairs written")
