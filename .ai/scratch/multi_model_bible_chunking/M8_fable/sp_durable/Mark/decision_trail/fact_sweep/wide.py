"""Mark's words that RP and SBLGNT parse differently in voice, tense, mood, person or kind of pronoun (Hebrews' rule, real() in greek_all.py), plus the
deponent pairs where one label says middle and the other passive. usage: wide.py MARK_DIR ROWS OUT.json"""
import json, re, sys
from pathlib import Path
rowsf, outf = Path(sys.argv[2]), Path(sys.argv[3]); sys.argv = [sys.argv[0], sys.argv[1]]; sys.path.insert(0, str(Path(__file__).resolve().parent)); import greek_all as g  # noqa: E402
R = [json.loads(x) for x in rowsf.read_text(encoding="utf-8").split("\n") if x]; t = lambda s: tuple(map(int, s.split(".")[1:])); out = []
for a, b in g.pairs():
    w = g.real(a, b); x, y = g.feats(a), g.feats(b); v = (str(x.get("voice")), str(y.get("voice")))
    if "voice" not in w and (v in (("middle deponent", "passive"), ("passive deponent", "middle"))): w = w + ["voice label (deponent)"]
    if not w: continue
    r = next(r for r in R if t(r["span"].split("-")[0]) <= t(a["ref"]) <= t(r["span"].split("-")[-1])); c, n = t(a["ref"]); e = r["span"].split("-"); said = []
    for k in ("boundary_rationale", "strongest_rejected_alternative", "device_notes"):
        z = r.get(k); z = z if isinstance(z, str) else " ".join(map(str, z or [])); said += [{"field": k, "sentence": s} for s in re.split(r"(?<=[.;])\s+(?=[A-Z\d])", z) if g.bare(a["token"]) in g.bare(s) and re.search(r"(?<![\d:])%d[:.]%d(?!\d)" % (c, n), s)]
    out.append({"verse": a["ref"], "differs_in": w, "rp": {"word": a["token"], "parse": a["parse_code"]["value"], "voice": x.get("voice"), "tense": x.get("tense"), "pos": x.get("part_of_speech")}, "sblgnt": {"word": b["token"], "parse": b["parse_code"]["value"], "voice": y.get("voice"), "tense": y.get("tense"), "lemma": b["lemma"]["value"]}, "row": r["decision_id"], "row_span": r["span"], "in_first_verse": a["ref"] == e[0], "in_last_verse": a["ref"] == e[-1], "row_sentences_quoting_it": said})
outf.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for o in out: print(o["verse"][5:], o["rp"]["word"], o["rp"]["parse"], "|", o["sblgnt"]["parse"], o["sblgnt"]["lemma"], "|", ",".join(o["differs_in"]), "|", o["row"], o["row_span"][5:], "FIRST" * o["in_first_verse"] + "LAST" * o["in_last_verse"], "| quoted", len(o["row_sentences_quoting_it"]), [s["sentence"][:260] for s in o["row_sentences_quoting_it"]][:2] if o["row_sentences_quoting_it"] else "")
print(len(out))
