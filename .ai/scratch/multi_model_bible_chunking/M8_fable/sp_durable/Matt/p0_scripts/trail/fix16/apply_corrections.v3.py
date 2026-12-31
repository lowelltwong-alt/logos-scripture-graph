"""v3 of apply_corrections (v2: mk_apply_v2.py), for corrections.v16: a correction may carry "then": [{"new", "sources"}, ...], sentences put in right after the corrected one,
and "own_words": true, which says that the new words are one reader's own replacement text for its false finding, so that sentence's sources stay as they are (R208: nothing else in the entry may differ).
Everything else is v2's: the old sentence must stand exactly once in the field, sentences and sources must match one for one, and OUT is create-only. "after_last" still adds a last sentence.
usage: apply_corrections.v3.py CORRECTIONS.json OUT.json STORIES.json ..."""
import json, re, sys
C = json.load(open(sys.argv[1], encoding="utf-8")); M = {}
SPL = lambda s: [x for x in re.split(r"(?<=[.?!])\s+", s.strip()) if x]  # noqa: E731
for p in sys.argv[3:]:
    for k, v in json.load(open(p, encoding="utf-8")).items():
        if k[-3:] in M: sys.exit("REFUSED: %s stands twice" % k)
        M[k[-3:]] = v
for c in C["corrections"]:
    e, f, then = M[c["decision"]], c["field"], c.get("then") or []
    s, src = SPL(e[f]), e["sources"][f]
    if len(s) != len(src): sys.exit("REFUSED: %s %s holds %d sentences and %d source lists" % (c["decision"], f, len(s), len(src)))
    for t in [c["new"]] + [x["new"] for x in then]:
        if len(SPL(t)) != 1: sys.exit("REFUSED: not one sentence in %s %s: %s" % (c["decision"], f, t[:60]))
    if any(not x.get("sources") for x in then): sys.exit("REFUSED: an added sentence of %s %s has no sources" % (c["decision"], f))
    if not c.get("sources"): sys.exit("REFUSED: a sentence of %s %s has no sources" % (c["decision"], f))
    if c.get("after_last"):
        if then or c.get("own_words"): sys.exit("REFUSED: after_last goes with no other mark")
        s.append(c["new"]); src.append(c["sources"])
    else:
        if s.count(c["old"]) != 1: sys.exit("REFUSED: the old sentence is not once in %s %s" % (c["decision"], f))
        i = s.index(c["old"])
        if c.get("own_words"):
            if then or c["sources"] != src[i]: sys.exit("REFUSED: a reader's own words change no source and add no sentence (%s %s)" % (c["decision"], f))
        s[i:i + 1] = [c["new"]] + [x["new"] for x in then]; src[i:i + 1] = [c["sources"]] + [x["sources"] for x in then]
    if len(set(s)) != len(s): sys.exit("REFUSED: a sentence would stand twice in %s %s" % (c["decision"], f))
    e[f] = " ".join(s)
open(sys.argv[2], "xb").write((json.dumps(M, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
print(len(M), "stories,", len(C["corrections"]), "corrections, most sentences in a corrected story:", max(len(SPL(M[c["decision"]]["story"])) for c in C["corrections"]))
