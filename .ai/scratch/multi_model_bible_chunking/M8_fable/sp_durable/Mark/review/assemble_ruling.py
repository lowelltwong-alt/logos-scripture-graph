"""Check a ruling on Mark's disputed boundaries and write ruling.json. Form only; it judges nothing.
Refused: an answer missing or doubled; spans that do not tile the window in order; a first division not written, or not over the
stretch; quoted words that do not stand in their verse in RP, SBLGNT or the WEB; a part left out or too short; two confidences for
a span or none; the writer's model. usage: assemble_ruling.py --todo TODO --first FIRST.json --answers ANSWERS.json --model M --out ruling.json | --selftest"""
import argparse, hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent; BK = HERE.parent if (HERE.parent / "tools").is_dir() else Path("Mark").resolve(); sys.path.insert(0, str(BK / "tools"))
import mark_lib  # noqa: E402
W = mark_lib.load_witnesses(); WEB = sorted(W["web"]); CONF = ("high", "medium", "medium_low", "low"); TEXT = {"ruling_in_plain_words": 40, "decided_by": 25, "best_case_against": 25, "why_it_did_not_win": 15, "what_would_change_it": 8, "still_open": 1}
sq = lambda s: re.sub(r"\s+", " ", s).strip().replace("ʼ", "’"); cv = lambda r: tuple(int(x) for x in r.split(".")[-2:])  # noqa: E731
sig = lambda s: re.sub("[⸀⸁⸂⸃⸄⸅⟦⟧]", "", sq(s))  # noqa: E731


def check(todo, first, ans, model):
    bad = []
    if model == "claude-opus-5-5": bad.append("the writer's model may not rule")
    fd = {x.get("q"): x.get("seams") for x in first.get("stretches", [])}; A = ans.get("rulings", [])
    if sorted(x.get("q") for x in A) != [q["q"] for q in todo["questions"]]: return bad + ["one ruling per question is needed"]
    for q in todo["questions"]:
        n = q["q"]; x = next(y for y in A if y["q"] == n); lo, hi = map(cv, q["window"]); win = [v for v in WEB if lo <= v <= hi]; got = []
        if not isinstance(fd.get(n), list) or not all(re.fullmatch(r"\d+:\d+/\d+:\d+", s) for s in fd[n]): bad.append("q%s: no first division, or a seam not in the form C:V/C:V" % n)
        try:
            for s in x["spans"]:
                a, b = (cv(p) for p in s.split("-")); got += [v for v in WEB if a <= v <= b]
                if not re.fullmatch(r"Mark\.\d+\.\d+-Mark\.\d+\.\d+", s) or a > b: bad.append("q%s: span %s" % (n, s))
        except (KeyError, ValueError, TypeError): bad.append("q%s: spans cannot be read" % n); continue
        if got != win: bad.append("q%s: the spans do not cover %s exactly once, in order" % (n, "-".join(q["window"])))
        if sorted(x.get("confidence") or {}) != sorted(x["spans"]) or any(c not in CONF for c in (x.get("confidence") or {}).values()): bad.append("q%s: one confidence per span, from %s" % (n, "/".join(CONF)))
        for k, m in TEXT.items():
            if len(str(x.get(k) or "").split()) < m: bad.append("q%s: %s is missing or under %d words" % (n, k, m))
        ev = x.get("evidence") or []
        if len(ev) < 3: bad.append("q%s: fewer than three pieces of evidence" % n)
        for e in ev:
            try: v = cv("x." + e["ref"].replace(":", ".")); w = e["words"]
            except (KeyError, ValueError, AttributeError): bad.append("q%s: an evidence entry cannot be read" % n); continue
            if len(sq(w)) < 3 or not any(sq(w) in sq(W[k][v]) or sig(w) in sig(W[k][v]) for k in W if v in W[k]): bad.append("q%s: %r does not stand in %s" % (n, w[:40], e["ref"]))
        if not isinstance(x.get("wrong_in_the_arguments"), list): bad.append("q%s: wrong_in_the_arguments must be a list, empty if nothing was wrong" % n)
    return bad


def selftest():
    long = " ".join(["word"] * 45); q = {"questions": [{"q": 1, "rows": ["a"], "window": ["Mark.13.1", "Mark.13.4"]}]}; F = {"stretches": [{"q": 1, "seams": ["13:2/13:3"]}]}
    ev = [{"claim": "c", "ref": "13:%d" % v, "words": " ".join(W["rp"][(13, v)].split()[:3])} for v in (1, 2, 3)]
    ok = lambda **k: {"rulings": [{"q": 1, "spans": ["Mark.13.1-Mark.13.4"], "confidence": {"Mark.13.1-Mark.13.4": "medium_low"}, "evidence": ev, "wrong_in_the_arguments": [], **{t: long for t in TEXT}, **k}]}  # noqa: E731
    two = ["Mark.13.1-Mark.13.2", "Mark.13.3-Mark.13.4"]; cf = {s: "medium" for s in two}; M = "claude-fable-5-2"
    C = [("good, one", ok(), F, M, 0), ("good, two", ok(spans=two, confidence=cf), F, M, 0), ("gap", ok(spans=["Mark.13.1-Mark.13.2"], confidence={"Mark.13.1-Mark.13.2": "medium"}), F, M, 1), ("overlap", ok(spans=["Mark.13.1-Mark.13.3", two[1]], confidence={"Mark.13.1-Mark.13.3": "low", two[1]: "low"}), F, M, 1),
         ("out of order", ok(spans=two[::-1], confidence=cf), F, M, 1), ("past the window", ok(spans=["Mark.13.1-Mark.13.5"], confidence={"Mark.13.1-Mark.13.5": "low"}), F, M, 1), ("confidence missing", ok(confidence={}), F, M, 1), ("confidence word", ok(confidence={"Mark.13.1-Mark.13.4": "sure"}), F, M, 1),
         ("invented words", ok(evidence=ev[:2] + [{"claim": "c", "ref": "13:3", "words": "λόγος ἄλλος"}]), F, M, 1), ("two pieces", ok(evidence=ev[:2]), F, M, 1), ("no case against", ok(best_case_against=""), F, M, 1), ("no first division", ok(), {"stretches": []}, M, 1), ("no ruling", {"rulings": []}, F, M, 1), ("writer's model", ok(), F, "claude-opus-5-5", 1), ("no list of faults", ok(wrong_in_the_arguments=None), F, M, 1)]
    fails = [n for n, a, f, m, w in C if bool(check(q, f, a, m)) != bool(w)]; print(json.dumps({"selftest": "FAIL" if fails else "PASS", "cases": len(C), "fails": fails})); return 1 if fails else 0


if __name__ == "__main__":
    if "--selftest" in sys.argv: sys.exit(selftest())
    ap = argparse.ArgumentParser()
    for k in ("todo", "first", "answers", "model", "out"): ap.add_argument("--" + k, required=True)
    a = ap.parse_args(); j = lambda p: json.loads(Path(p).read_text(encoding="utf-8")); T, F, A = j(a.todo), j(a.first), j(a.answers); bad = check(T, F, A, a.model)  # noqa: E731
    if bad: print("REFUSED"); print("\n".join("- " + b for b in bad)); sys.exit(1)
    b = (json.dumps({"schema": "m8_mark_ruling.v1", "book": "Mark", "judge_model": a.model, "rows_sha256": T["rows_sha256"], "packet": T["files"], "first_division": F["stretches"], "rulings": A["rulings"], "assembled_by": "assemble_ruling.py (form only; no judgement)"}, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
    Path(a.out).write_bytes(b); print(json.dumps({"ruling_sha256": hashlib.sha256(b).hexdigest(), "spans": {x["q"]: x["spans"] for x in A["rulings"]}}))
