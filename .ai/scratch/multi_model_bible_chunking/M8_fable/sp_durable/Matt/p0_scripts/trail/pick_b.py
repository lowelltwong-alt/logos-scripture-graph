"""Part (b) of the confirm lane: every decision with an entry or story statement K1-K4 called false (worklists, words, row statements), plus the 20 decisions the third writing changed most (by changed words), not already listed.
usage: pick_b.py BEFORE.json AFTER.json WORKLIST... --extra EXTRA.json --words-dec 060,124 OUT.json (create-only)"""
import json, re, sys
a = sys.argv; i = a.index("--extra"); B, A = ({k[-3:]: v for k, v in json.load(open(f, encoding="utf-8")).items()} for f in a[1:3]); WL = sum((json.load(open(f, encoding="utf-8")) for f in a[3:i]), [])
EX = json.load(open(a[i + 1], encoding="utf-8")); wd = a[a.index("--words-dec") + 1].split(","); out = a[-1]
false = {o["id"] for o in WL if o["kind"] == "false"} | {x["id"] for x in EX if re.fullmatch(r"\d{3}", x["id"])} | set(wd)
F = ("reason", "story", "would_change_it", "still_open"); w = lambda s: re.findall(r"\w+", s.lower())  # noqa: E731
def changed(d):
    import difflib; return sum(len(w(A[d][f])) + len(w(B[d][f])) - 2 * sum(b.size for b in difflib.SequenceMatcher(None, w(B[d][f]), w(A[d][f])).get_matching_blocks()) for f in F)
rank = sorted((d for d in A if d not in false), key=lambda d: (-changed(d), d)); more = rank[:20]
json.dump({"false_called": sorted(false), "most_changed": more, "changed_words": {d: changed(d) for d in more}}, open(out, "x", encoding="utf-8", newline="\n"), indent=1); print("false-called", len(false), "| most changed", more[:20])
