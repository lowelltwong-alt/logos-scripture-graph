"""Every twin word of Hebrews (the same word in RP and SBLGNT, as the layer pairs them) that the two editions' parsed texts read differently in
ANY feature: case, gender, number, person, tense, voice, mood, kind of pronoun, part of speech. First run with --tab to see the raw pairs of values."""
import json, re, sys, unicodedata
from collections import Counter
from pathlib import Path
H = Path(sys.argv[1]); W = {}
for l in (H / "lexical/mark_words.v1.jsonl").open(encoding="utf-8"):
    r = json.loads(l); W[r["id"]] = r
bare = lambda s: re.sub(r"[^α-ω]", "", "".join(c for c in unicodedata.normalize("NFD", s.lower().replace("ς", "σ")) if not unicodedata.combining(c)))
def feats(r):
    d = {k: str(v).lower() for k, v in (r["parse_decoded"]["value"] or {}).items()}
    if d.get("form") and not d.get("mood"): d["mood"] = d["form"]
    d.pop("form", None); return d
def pairs():
    for r in W.values():
        t = (r.get("twin") or {}).get("value") if r["witness"] == "rp" else None
        if t in W: yield r, W[t]
if __name__ == "__main__" and "--tab" in sys.argv:
    C = {}; n = 0
    for a, b in pairs():
        n += 1; x, y = feats(a), feats(b)
        for k in set(x) | set(y):
            if x.get(k) != y.get(k): C.setdefault(k, Counter())[(x.get(k), y.get(k), bare(a["token"]) == bare(b["token"]))] += 1
    print("pairs", n, "rp words", sum(r["witness"] == "rp" for r in W.values()))
    for k, c in C.items(): print(k, c.most_common(16))


def real(a, b):
    """The features the two editions truly read differently. Case, gender and number are greek_disagreements.v1's own 19 (kept as they are).
    Left out, as naming and not reading: second aorist or perfect against aorist or perfect; deponent labels against middle or passive; word-class names
    (adverb against adjective, pronoun against adjective); a feature one scheme does not mark."""
    x, y = feats(a), feats(b); L = (b.get("lemma") or {}).get("value"); w = []
    if {x.get("voice"), y.get("voice")} == {"middle", "passive"}: w.append("voice")
    if {x.get("tense"), y.get("tense")} == {"present", "aorist"}: w.append("tense")
    if x.get("mood") and y.get("mood") and x["mood"] != y["mood"]: w.append("mood")
    if x.get("person") and y.get("person") and x["person"] != y["person"]: w.append("person")
    if "pronoun" in x.get("part_of_speech", "") and L in ("τις", "τίς") and (("indefinite" in x["part_of_speech"]) != (L == "τις")): w.append("kind of pronoun")
    return w


if __name__ == "__main__" and "--tab" not in sys.argv:   # usage: greek_all.py HEB_FOLDER ROWS.jsonl V1.json OUT.json
    import hashlib
    rb = Path(sys.argv[2]).read_bytes(); rows = [json.loads(l) for l in rb.decode("utf-8").split("\n") if l]; v1 = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8")); t = lambda s: tuple(map(int, s.split(".")[1:]))
    have = {(p["verse"], bare(p["rp"]["word"])): p for p in v1["pairs"]}; out = []; K = {"voice": "voice", "tense": "tense", "mood": "mood", "person": "person", "kind of pronoun": "part_of_speech"}
    for a, b in pairs():
        key = (a["ref"], bare(a["token"])); w = real(a, b)
        if key in have:
            p = have.pop(key); p["differs_in"] = p["differs_in"] + w; p["found_by"] = "the first list (case, gender, number)"; out.append(p)
        elif w:
            r = next(r for r in rows if t(r["span"].split("-")[0]) <= t(a["ref"]) <= t(r["span"].split("-")[-1])); c, v = t(a["ref"]); e = [r["span"].split("-")[0], r["span"].split("-")[-1]]
            said = [{"field": k, "text": s} for k in ("boundary_rationale", "strongest_rejected_alternative", "device_notes", "confidence_reason") for s in re.split(r"(?<=[.;])\s+(?=[A-Z\d])", r.get(k) or "") if re.search(r"(?<![\d:])%d[:.]%d(?!\d)" % (c, v), s) and re.search(r"pars|middle|passive|aorist|present|tense|voice|imperative|interrogative|indefinite|question|differ|subjunctive|participle", s, re.I)]
            out.append({"verse": a["ref"], "same_form": True, "differs_in": w, "rp": {"word": a["token"], "code": a["parse_code"]["value"], "reads": {k: feats(a).get(K[k]) for k in w}, "source": "Robinson-Pierpont parsed text, " + a["parse_code"]["src"], "tier": "REPORTED"},
                        "sbl": {"word": b["token"], "code": b["parse_code"]["value"], "reads": {k: (b["lemma"]["value"] + (" (interrogative)" if b["lemma"]["value"] == "τίς" else " (indefinite)")) if k == "kind of pronoun" else feats(b).get(K[k]) for k in w}, "source": "MorphGNT SBLGNT, " + b["parse_code"]["src"], "tier": "REPORTED"},
                        "row": r["decision_id"], "row_span": r["span"], "row_confidence": r["confidence"], "in_first_verse": a["ref"] == e[0], "in_last_verse": a["ref"] == e[1], "row_says": said or "NOTHING: the row does not mention it", "found_by": "the wider search of 2026-12-14, after the Sonnet reader named 3:16 and 10:32"})
    assert not have, have.keys(); out.sort(key=lambda p: t(p["verse"]))
    b = (json.dumps({"schema": "m8_heb_greek_disagreements.v2", "book": "Heb", "rows_sha256": hashlib.sha256(rb).hexdigest(), "supersedes": "greek_disagreements.v1.json", "count": len(out), "verses": len({p["verse"] for p in out}), "pairs": out}, ensure_ascii=False, indent=1) + "\n").encode("utf-8"); Path(sys.argv[4]).write_bytes(b); print(len(out), "words in", len({p["verse"] for p in out}), "verses")
    for p in out:
        if p["found_by"].startswith("the wider"): print(p["verse"], p["rp"]["word"], p["rp"]["reads"], p["sbl"]["word"], p["sbl"]["reads"], p["row"][7:], p["row_span"], "FIRST" if p["in_first_verse"] else "", "LAST" if p["in_last_verse"] else "", [s["text"][:330] for s in p["row_says"]] if isinstance(p["row_says"], list) else "silent")
