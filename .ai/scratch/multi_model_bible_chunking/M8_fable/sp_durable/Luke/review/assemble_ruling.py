"""Check the judge's three files (FIRST.json, ANSWERS.json, AFTER_ROWS.json) and write ruling.json. Form only: it judges no argument. Create-only.
usage: assemble_ruling.py --todo TODO.json --out-dir OUT --model MODEL"""
import argparse, hashlib, json, re, sys
from pathlib import Path
sys.dont_write_bytecode = True; sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent; sys.path.insert(0, str(HERE.parent / "tools"))
import luke_lib  # noqa: E402
ap = argparse.ArgumentParser(); ap.add_argument("--todo", required=True); ap.add_argument("--out-dir", required=True); ap.add_argument("--model", required=True); a = ap.parse_args()
T = json.loads(Path(a.todo).read_text(encoding="utf-8")); D = Path(a.out_dir); W = luke_lib.load_witnesses(); web = W.get("web") or luke_lib.load_web_clean(); E = []; order = sorted(web)
sq = lambda s: re.sub("[⸀⸁⸂⸃⸄⸅]", "", " ".join(str(s).split()).replace("ʼ", "’").replace("‘", "’").replace("“", "").replace("”", "").replace('"', "")).lower()  # noqa: E731
v = lambda s: tuple(int(x) for x in s.split(":"))  # noqa: E731
def load(n):
    try: return json.loads((D / n).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e: sys.exit("REFUSED: %s: %s" % (n, e))
F, N, R = load("FIRST.json"), load("ANSWERS.json"), load("AFTER_ROWS.json"); lo, hi = (tuple(int(x) for x in r.split(".")[1:]) for r in T["first_window"])
def seam(s, where):
    m = re.fullmatch(r"(\d+:\d+)/(\d+:\d+)", str(s))
    if not m or v(m[1]) not in web or v(m[2]) not in web or order.index(v(m[2])) != order.index(v(m[1])) + 1: E.append("%s: %r is not a seam between two verses that follow each other" % (where, s)); return
    if not (lo <= v(m[1]) and v(m[2]) <= hi): E.append("%s: %s lies outside the stretch" % (where, s))
if not isinstance(F.get("seams"), list): E.append("FIRST.json: seams is not a list")
else:
    for s in F["seams"]: seam(s, "FIRST.json")
    if set(F.get("why") or {}) != set(F["seams"]): E.append("FIRST.json: why does not have one sentence for each seam")
TEXT = ("ruling_in_plain_words", "decided_by", "best_case_against", "why_it_did_not_win", "what_would_change_it", "still_open")
def rulings(L, where):
    if [x.get("seam") for x in L] != T["seams_to_decide"]: E.append("%s: the seams are not %s, in that order" % (where, T["seams_to_decide"])); return
    for x in L:
        w = "%s %s" % (where, x["seam"])
        if not isinstance(x.get("cut"), bool): E.append(w + ": cut is not true or false")
        if x.get("confidence") not in ("high", "medium", "medium_low", "low"): E.append(w + ": confidence")
        for k in TEXT:
            if not str(x.get(k) or "").strip(): E.append("%s: %s is empty" % (w, k))
        n = len(re.findall(r"[.!?](?:\s|$|[”\"’)])", str(x.get("ruling_in_plain_words"))))
        if not 4 <= n <= 9: E.append("%s: ruling_in_plain_words has %d sentences, not four to eight" % (w, n))
        ev = x.get("evidence") or []
        if len(ev) < 3: E.append(w + ": fewer than three pieces of evidence")
        for e in ev:
            r = str(e.get("ref")); ok = re.fullmatch(r"\d+:\d+", r) and v(r) in web
            if not ok: E.append("%s: %r is not a verse" % (w, r)); continue
            if not str(e.get("claim") or "").strip() or not sq(e.get("words") or ""): E.append("%s: an empty claim or words at %s" % (w, r))
            elif not any(sq(e["words"]) in sq(t.get(v(r), "")) for t in (W["rp"], W["sbl"], web)): E.append("%s: the words %r do not stand in %s" % (w, e["words"][:60], r))
        for y in x.get("wrong_in_the_arguments", []):
            if not all(str(y.get(k) or "").strip() for k in ("where", "what", "should_say")): E.append(w + ": wrong_in_the_arguments has an empty field")
rulings(N.get("rulings") or [], "ANSWERS.json")
for k in ("rule_followed", "are_the_two_places_alike"):
    if not str(N.get(k) or "").strip(): E.append("ANSWERS.json: %s is empty" % k)
for x in N.get("other_cuts_seen", []): seam(x.get("seam"), "other_cuts_seen")
if not isinstance(R.get("ruling_changes"), bool) or not str(R.get("why") or "").strip() or not isinstance(R.get("wrong_in_the_rows"), list): E.append("AFTER_ROWS.json: ruling_changes, why or wrong_in_the_rows")
elif R["ruling_changes"]: rulings(R.get("new_rulings") or [], "AFTER_ROWS.json")
if E: sys.exit("REFUSED:\n- " + "\n- ".join(E))
fin = R["new_rulings"] if R["ruling_changes"] else N["rulings"]; cut = {x["seam"]: x["cut"] for x in fin}; edges = [v("21:9")] + sorted([v(s.split("/")[0]) for s, c in cut.items() if c] + [v(s.split("/")[0]) for s in T["fixed_seams"]]) + [v("21:36")]
spans = ["Luke.%d.%d-Luke.%d.%d" % (*order[order.index(p) + 1], *q) for p, q in zip(edges, edges[1:])]; sha = lambda n: hashlib.sha256((D / n).read_bytes()).hexdigest()  # noqa: E731
o = {"schema": "m8_luke_ruling.v1", "book": "Luke", "role": "judge", "not": "this is not the confirm pass", "judge_model": a.model, "rows_sha256": T["rows_sha256"], "packet": T["files"], "todo_sha256": hashlib.sha256(Path(a.todo).read_bytes()).hexdigest(), "inputs": {n: sha(n) for n in ("FIRST.json", "ANSWERS.json", "AFTER_ROWS.json")}, "first_division": F, "ruling_before_the_rows": N, "after_the_rows": R, "final_cuts": cut, "spans_of_21:10-21:36": spans}
b = (json.dumps(o, ensure_ascii=False, indent=1) + "\n").encode("utf-8")
with open(D / "ruling.json", "xb") as fh: fh.write(b)
print(json.dumps({"ruling_sha256": hashlib.sha256(b).hexdigest(), "final_cuts": cut, "spans": spans, "changed_after_the_rows": R["ruling_changes"]}))
